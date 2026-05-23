from email.policy import default

from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional, TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from database.models.users import User
    from database.models.assessment import Assessment
    from database.models.patient_info import PatientInfo

class AssessmentSession(SQLModel, table=True):
    __tablename__ = "assessment_sessions"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id")
    status: str = Field(nullable=False)
    started_at: datetime = Field(nullable=False)
    completed_at: Optional[datetime] = Field(default=None)

    user: "User" = Relationship(back_populates="assessment_sessions")
    assessments: List["Assessment"] = Relationship(back_populates="assessment_session")
    patient_info: Optional["PatientInfo"] = Relationship(
        back_populates="assessment_session", 
        sa_relationship_kwargs={"uselist": False}
    )

