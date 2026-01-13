from pydantic import BaseModel
from typing import List

class AnswerSchema(BaseModel):
    id: int
    answer_text: str
    score: int

    class Config:
        orm_mode = True

class QuestionSchema(BaseModel):
    id: int
    question: str
    answers: List[AnswerSchema]

    class Config:
        orm_mode = True

class SubmitAnswerItem(BaseModel):
    question_bai_id: int
    answers_id: int

class SubmitBAIForm(BaseModel):
    answers: List[SubmitAnswerItem]

class SubmitInfoForm(BaseModel):
    patinet_name: str
    age: int

class BAIResult(BaseModel):
    total_score: int
    category: str

    class Config:
        orm_mode = True
