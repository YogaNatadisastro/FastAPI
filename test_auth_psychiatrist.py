import uuid

from fastapi.testclient import TestClient
from sqlmodel import Session, select

from core.security import decode_token
from database.config.config import settings
from database.config.db import engine
from database.models.roles import Role
from main import app


client = TestClient(app)


def _ensure_default_roles() -> None:
    with Session(engine) as db:
        statement = select(Role).where(Role.role_name.in_(["patient", "psychiatrist"]))
        existing_roles = {role.role_name for role in db.exec(statement).all()}
        missing_roles = [
            role_name
            for role_name in ["patient", "psychiatrist"]
            if role_name not in existing_roles
        ]
        for role_name in missing_roles:
            db.add(Role(role_name=role_name))
        if missing_roles:
            db.commit()


def _build_unique_psychiatrist_credentials() -> tuple[str, str, str]:
    unique_id = uuid.uuid4().hex[:8]
    username = f"psychiatrist_{unique_id}"
    email = f"{username}@example.com"
    password = "PsychiatristPass123!"
    return username, email, password


def test_register_psychiatrist_user_with_valid_admin_code():
    _ensure_default_roles()
    username, email, password = _build_unique_psychiatrist_credentials()

    response = client.post(
        "/auth/register",
        json={
            "username": username,
            "email": email,
            "password": password,
            "admin_code": settings.ADMIN_ACCESS_CODE,
        },
    )

    assert response.status_code == 200, response.text
    payload = response.json()
    assert payload["username"] == username
    assert payload["email"] == email
    assert payload["role"]["role_name"] == "psychiatrist"
    assert isinstance(payload["id"], int)


def test_login_psychiatrist_user_returns_token_with_psychiatrist_role():
    _ensure_default_roles()
    username, email, password = _build_unique_psychiatrist_credentials()

    register_response = client.post(
        "/auth/register",
        json={
            "username": username,
            "email": email,
            "password": password,
            "admin_code": settings.ADMIN_ACCESS_CODE,
        },
    )
    assert register_response.status_code == 200, register_response.text
    user_id = register_response.json()["id"]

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

    token_payload = decode_token(login_payload["access_token"])
    assert token_payload["sub"] == str(user_id)
    assert token_payload["role"] == "psychiatrist"
