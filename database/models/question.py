from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from database.models.question_type import QuestionType
    from database.models.answers import Answers

class Question(SQLModel, table=True):
    __tablename__ = "questions"

    id: int | None = Field(default=None, primary_key=True)
    question: str = Field(index=True, nullable=False)
    sub_category: str = Field(index=True, nullable=False)
    order_number: Optional[int] = Field(nullable=False)
    question_type_id: int = Field(foreign_key="question_type.id")

    question_type: "QuestionType" = Relationship(back_populates="questions")
    answers: List["Answers"] = Relationship(back_populates="question")