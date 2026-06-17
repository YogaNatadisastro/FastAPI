from datetime import datetime
from typing import TYPE_CHECKING, List, Optional

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from database.models.assessment import Assessment
    from database.models.patient_info import PatientInfo
    from database.models.users import User

class AssessmentSession(SQLModel, table=True):
    __tablename__: str = "assessment_sessions"

    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id")
    psychiatrist_id: int | None = Field(default=None, foreign_key="users.id")
    status: str = Field(nullable=False)
    started_at: datetime = Field(nullable=False)
    completed_at: Optional[datetime] = Field(default=None)

    user: "User" = Relationship(
        back_populates="assessment_sessions",
        sa_relationship_kwargs={"foreign_keys": "AssessmentSession.user_id"},
    )
    psychiatrist: Optional["User"] = Relationship(
        back_populates="handled_assessment_sessions",
        sa_relationship_kwargs={"foreign_keys": "AssessmentSession.psychiatrist_id"},
    )
    assessments: List["Assessment"] = Relationship(back_populates="assessment_session")
    patient_info: Optional["PatientInfo"] = Relationship(
        back_populates="assessment_session", 
        sa_relationship_kwargs={"uselist": False}
    )

