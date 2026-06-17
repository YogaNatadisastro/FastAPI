from typing import TYPE_CHECKING, List, Optional

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from database.models.assessment import Assessment
    from database.models.question import Question

class Answers(SQLModel, table=True):
    __tablename__: str = 'answers'

    id: int | None = Field(default=None, primary_key=True)
    assessment_id: int = Field(foreign_key="assessments.id")
    question_id: int = Field(foreign_key="questions.id")
    score_value: int = Field(nullable=False)

    assessment: "Assessment" = Relationship(back_populates="answers")
    question: "Question" = Relationship(back_populates="answers")
