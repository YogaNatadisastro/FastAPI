from pydantic import BaseModel
from datetime import datetime
from typing import List

class AnswerDetail(BaseModel):
    id: int
    answers: str
    score: int

    class Config:
        orm_mode = True

class QuestionDetail (BaseModel):
    id: int
    questions_text: str

    class Config:
        orm_mode = True

class FormSubmittedItem(BaseModel):
    id: int
    question: QuestionDetail
    answer: AnswerDetail
    created_at: datetime

    class Config: 
        orm_mode = True

class UserSummary(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        orm_mode = True

class FormInfoSummary(BaseModel):
    id: int
    patinet_name: str
    age: int

    class Config:
        orm_mode = True

class BAIFormResult(BaseModel):
    user: UserSummary
    form_id: int
    form_info: FormInfoSummary
    total_score: int
    category: str
    answers: List[FormSubmittedItem]

    class Config: 
        orm_mode = True