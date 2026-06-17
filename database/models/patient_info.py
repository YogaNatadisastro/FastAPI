from datetime import date, datetime
from typing import TYPE_CHECKING, List, Optional

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from database.models.assessment_session import AssessmentSession

class PatientInfo(SQLModel, table=True):
    __tablename__: str = "patient_info"

    id: int | None = Field(default=None, primary_key=True)
    assessment_session_id: int = Field(foreign_key="assessment_sessions.id", nullable=False)
    name: str = Field(nullable=False)
    birth_date: date = Field(nullable=False)
    gender: str = Field(nullable=False)
    contact: str = Field(nullable=False)
    created_at: datetime = Field(nullable=False)

    assessment_session: "AssessmentSession" = Relationship(back_populates="patient_info")
