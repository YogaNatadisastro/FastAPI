import uuid

from fastapi.testclient import TestClient
from sqlmodel import Session, select

from database.config.db import engine
from database.models.question import Question
from database.models.roles import Role
from main import app


client = TestClient(app)


def _ensure_default_roles() -> None:
    with Session(engine) as db:
        statement = select(Role).where(Role.role_name.in_(["patient", "psychiatrist"]))
        existing_roles = {role.role_name for role in db.exec(statement).all()}
        missing = [name for name in ["patient", "psychiatrist"] if name not in existing_roles]
        for role_name in missing:
            db.add(Role(role_name=role_name))
        if missing:
            db.commit()


def _get_questions_from_real_db(question_type_id: int, required_count: int):
    with Session(engine) as db:
        statement = (
            select(Question)
            .where(Question.question_type_id == question_type_id)
            .order_by(Question.order_number)
        )
        questions = db.exec(statement).all()
    assert len(questions) >= required_count, (
        f"DB must contain at least {required_count} questions for question_type_id={question_type_id}. "
        f"Found {len(questions)}."
    )
    return questions[:required_count]


def test_full_assessment_flow_with_real_db_data():
    _ensure_default_roles()

    unique_id = uuid.uuid4().hex[:8]
    username = f"patient_{unique_id}"
    email = f"{username}@example.com"
    password = "PatientPass123!"

    register_response = client.post(
        "/auth/register",
        json={
            "username": username,
            "email": email,
            "password": password,
        },
    )
    assert register_response.status_code == 200, register_response.text
    register_payload = register_response.json()
    assert register_payload["username"] == username
    assert register_payload["email"] == email
    assert register_payload["role"]["role_name"] == "patient"
    user_id = register_payload["id"]

    login_response = client.post(
        "/auth/login",
        json={
            "username": username,
            "password": password,
        },
    )
    assert login_response.status_code == 200, login_response.text
    login_payload = login_response.json()
    assert login_payload["token_type"] == "bearer"
    assert login_payload["access_token"]

    start_response = client.post("/assessment/start", json={"user_id": user_id})
    assert start_response.status_code == 200, start_response.text
    session_id = start_response.json()["session_id"]
    assert isinstance(session_id, int)

    gad7_questions = _get_questions_from_real_db(question_type_id=1, required_count=7)
    gad7_answers = [{"question_id": q.id, "score_value": 1} for q in gad7_questions]
    expected_gad7_total = sum(item["score_value"] for item in gad7_answers)

    submit_gad7_response = client.post(
        "/assessment/submit/gad7",
        json={"session_id": session_id, "answers": gad7_answers},
    )
    assert submit_gad7_response.status_code == 200, submit_gad7_response.text
    gad7_submit_payload = submit_gad7_response.json()
    assert gad7_submit_payload["session_id"] == session_id
    assert "GAD-7 submitted successfully" in gad7_submit_payload["message"]

    hads_questions = _get_questions_from_real_db(question_type_id=2, required_count=14)
    hads_answers = [{"question_id": q.id, "score_value": 2} for q in hads_questions]
    expected_hads_total = sum(item["score_value"] for item in hads_answers)

    submit_hads_response = client.post(
        "/assessment/submit/hads",
        json={"session_id": session_id, "answers": hads_answers},
    )
    assert submit_hads_response.status_code == 200, submit_hads_response.text
    hads_submit_payload = submit_hads_response.json()
    assert hads_submit_payload["session_id"] == session_id
    assert "HADS submitted successfully" in hads_submit_payload["message"]

    result_response = client.get(f"/assessment/result/{session_id}")
    assert result_response.status_code == 200, result_response.text
    result_payload = result_response.json()

    assert result_payload["session_id"] == session_id
    assert result_payload["gad7_result"] is not None
    assert result_payload["hads_result"] is not None

    assert result_payload["gad7_result"]["total_score"] == expected_gad7_total
    assert isinstance(result_payload["gad7_result"]["interpretation"], str)
    assert result_payload["gad7_result"]["interpretation"]

    assert result_payload["hads_result"]["total_score"] == expected_hads_total
    assert isinstance(result_payload["hads_result"]["anxiety_score"], int)
    assert isinstance(result_payload["hads_result"]["depression_score"], int)
    assert result_payload["hads_result"]["anxiety_score"] + result_payload["hads_result"]["depression_score"] == expected_hads_total
    assert isinstance(result_payload["hads_result"]["interpretation"], str)
    assert result_payload["hads_result"]["interpretation"]


def test_get_assessment_result_by_user_id_with_real_db_data():
    _ensure_default_roles()

    unique_id = uuid.uuid4().hex[:8]
    username = f"patient_{unique_id}"
    email = f"{username}@example.com"
    password = "PatientPass123!"

    register_response = client.post(
        "/auth/register",
        json={
            "username": username,
            "email": email,
            "password": password,
        },
    )
    assert register_response.status_code == 200, register_response.text
    user_id = register_response.json()["id"]

    start_response = client.post("/assessment/start", json={"user_id": user_id})
    assert start_response.status_code == 200, start_response.text
    session_id = start_response.json()["session_id"]

    gad7_questions = _get_questions_from_real_db(question_type_id=1, required_count=7)
    gad7_answers = [{"question_id": q.id, "score_value": 1} for q in gad7_questions]
    expected_gad7_total = sum(item["score_value"] for item in gad7_answers)

    submit_gad7_response = client.post(
        "/assessment/submit/gad7",
        json={"session_id": session_id, "answers": gad7_answers},
    )
    assert submit_gad7_response.status_code == 200, submit_gad7_response.text

    hads_questions = _get_questions_from_real_db(question_type_id=2, required_count=14)
    hads_answers = [{"question_id": q.id, "score_value": 2} for q in hads_questions]
    expected_hads_total = sum(item["score_value"] for item in hads_answers)

    submit_hads_response = client.post(
        "/assessment/submit/hads",
        json={"session_id": session_id, "answers": hads_answers},
    )
    assert submit_hads_response.status_code == 200, submit_hads_response.text

    result_by_user_response = client.get(f"/assessment/result/user/{user_id}")
    assert result_by_user_response.status_code == 200, result_by_user_response.text
    result_by_user_payload = result_by_user_response.json()

    assert result_by_user_payload["user_id"] == user_id
    assert isinstance(result_by_user_payload["results"], list)
    assert result_by_user_payload["results"]

    session_result = next(
        (
            item
            for item in result_by_user_payload["results"]
            if item["session_id"] == session_id
        ),
        None,
    )
    assert session_result is not None
    assert session_result["gad7_result"] is not None
    assert session_result["hads_result"] is not None

    assert session_result["gad7_result"]["total_score"] == expected_gad7_total
    assert session_result["hads_result"]["total_score"] == expected_hads_total
    assert (
        session_result["hads_result"]["anxiety_score"]
        + session_result["hads_result"]["depression_score"]
        == expected_hads_total
    )
