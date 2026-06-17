from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database.config.db import get_db
from schemas.forms import (AssessmentResponse, GAD7SubmitRequest,
                           HADSSubmitRequest, SessionResultResponse,
                           StartSessionRequest, StartSessionResponse,
                           UserSessionResultsResponse)
from services.forms.form_service import FormBAIService

router = APIRouter(prefix="/assessment", tags=["Assessment"])
form_service = FormBAIService()

@router.post("/start", response_model=StartSessionResponse)
def start_assessment(request: StartSessionRequest, db: Session = Depends(get_db)):
    session = form_service.start_session(db=db, user_id=request.user_id, patient_data=request.patient)
    
    if session.id is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to start assessment session"
        )
    return StartSessionResponse(session_id=session.id)

@router.post("/submit/gad7", response_model=AssessmentResponse)
def submit_gad7(request: GAD7SubmitRequest, db: Session = Depends(get_db)):
    assessment = form_service.submit_gad7(
        db=db,
        session_id=request.session_id,
        answers=request.answers
    )
    assert assessment.id is not None, "Assessment cannot be None after submission"
    
    return AssessmentResponse(
        assessment_id=assessment.id,
        session_id=request.session_id,
        message="GAD-7 submitted successfully. Please proceed to HADS form"
    )

@router.post("/submit/hads", response_model=AssessmentResponse)
def submit_hads(request: HADSSubmitRequest, db: Session = Depends(get_db)):
    assessment = form_service.submit_hads(
        db=db,
        session_id=request.session_id,
        answers=request.answers
    )
    assert assessment.id is not None, "Assessment cannot be None after submission"

    return AssessmentResponse(
        assessment_id=assessment.id,
        session_id=request.session_id,
        message="HADS submitted successfully. Assessment session completed."
    )

@router.get("/result/{session_id}", response_model=SessionResultResponse)
def get_result(session_id: int, db: Session = Depends(get_db)):
    return form_service.get_session_result(db=db, session_id=session_id)

@router.get("/result/user/{user_id}", response_model=UserSessionResultsResponse)
def get_result_by_user_id(user_id: int, db: Session = Depends(get_db)):
    return form_service.get_user_results(db=db, user_id=user_id)
