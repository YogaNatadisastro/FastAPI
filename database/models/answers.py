from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from database.models.question import Question
    from database.models.assessment import Assessment

class Answers(SQLModel, table=True):
    __tablename__ = "answers"

    id: int | None = Field(default=None, primary_key=True)
    assessment_id: int = Field(foreign_key="assessments.id")
    question_id: int = Field(foreign_key="questions.id")
    score_value: int = Field(nullable=False)

    assessment: "Assessment" = Relationship(back_populates="answers")
    question: "Question" = Relationship(back_populates="answers")
