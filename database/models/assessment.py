from datetime import datetime
from typing import TYPE_CHECKING, List, Optional

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from database.models.answers import Answers
    from database.models.assessment_result import AssessmentResult
    from database.models.assessment_session import AssessmentSession
    from database.models.question_type import QuestionType

class Assessment(SQLModel, table=True):
    __tablename__: str = "assessments"

    id: int | None = Field(default=None, primary_key=True)
    assessment_session_id: int = Field(foreign_key="assessment_sessions.id")
    question_type_id: int = Field(foreign_key="question_type.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    assessment_session: "AssessmentSession" = Relationship(back_populates="assessments")
    question_type: "QuestionType" = Relationship(back_populates="assessments")
    answers: List["Answers"] = Relationship(back_populates="assessment")
    assessment_result: "AssessmentResult" = Relationship(back_populates="assessment")
