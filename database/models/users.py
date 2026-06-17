# Refactor User model using SQLModel
from datetime import datetime
from typing import TYPE_CHECKING, List

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from database.models.assessment_session import AssessmentSession
    from database.models.roles import Role

class User(SQLModel, table=True):
    __tablename__: str = "users"

    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(index=True, nullable=False)
    email: str = Field(index=True, unique=True, nullable=False)
    password: str = Field(nullable=False)
    role_id: int = Field(foreign_key="roles.id")

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    role: "Role" = Relationship(back_populates="users")
    assessment_sessions: List["AssessmentSession"] = Relationship(
        back_populates="user",
        sa_relationship_kwargs={"foreign_keys": "AssessmentSession.user_id"},
    )
    handled_assessment_sessions: List["AssessmentSession"] = Relationship(
        back_populates="psychiatrist",
        sa_relationship_kwargs={"foreign_keys": "AssessmentSession.psychiatrist_id"},
    )