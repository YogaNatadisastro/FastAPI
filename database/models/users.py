# Refactor User model using SQLModel
from sqlmodel import Field, SQLModel, Relationship
from typing import List, Optional, TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from database.models.roles import Role
    from database.models.assessment_session import AssessmentSession

class User(SQLModel, table=True):
    __tablename__ = "users"

    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(index=True, nullable=False)
    email: str = Field(index=True, unique=True, nullable=False)
    password: str = Field(nullable=False)
    role_id: int = Field(foreign_key="roles.id")

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    role: "Role" = Relationship(back_populates="users")
    assessment_sessions: List["AssessmentSession"] = Relationship(back_populates="user")

    