from datetime import date
from typing import List, Optional

from pydantic import BaseModel, Field


# new schema
# Request Schemas
class PatientInfoInput(BaseModel):
    name: str
    birth_date: date
    gender: str 
    contact: str

class AnswerInput(BaseModel):
    question_id: int
    score_value: int = Field(ge=0, le=3)

class StartSessionRequest(BaseModel):
    user_id: int
    patient: PatientInfoInput

class GAD7SubmitRequest(BaseModel):
    session_id: int
    answers: List[AnswerInput] = Field(min_length=7, max_length=7)

class HADSSubmitRequest(BaseModel):
    session_id: int
    answers: List[AnswerInput] = Field(min_length=14, max_length=14)


# Response Schemas
class StartSessionResponse(BaseModel):
    session_id: int

class AssessmentResponse(BaseModel):
    assessment_id: int
    session_id: int
    message: str

class GAD7Result(BaseModel):
    total_score: int
    interpretation: str

class HADSResult(BaseModel):
    total_score: int
    anxiety_score: int
    depression_score: int
    interpretation: str

class SessionResultResponse(BaseModel):
    session_id: int
    gad7_result: Optional[GAD7Result] = None
    hads_result: Optional[HADSResult] = None

class UserSessionResultsResponse(BaseModel):
    user_id: int
    results: List[SessionResultResponse]