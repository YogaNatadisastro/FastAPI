from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from database.models.question import Question
    from database.models.assessment import Assessment

class QuestionType(SQLModel, table=True):
    __tablename__ = "question_type"

    id: int | None = Field(default=None, primary_key=True)
    question_name: str = Field(index=True, nullable=False)
    description: str = Field(index=True, nullable=False)

    questions: List["Question"] = Relationship(back_populates="question_type")
    assessments: List["Assessment"] = Relationship(back_populates="question_type")