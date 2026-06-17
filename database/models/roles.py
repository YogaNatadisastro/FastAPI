from typing import TYPE_CHECKING, List, Optional

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from database.models.users import User

class Role(SQLModel, table=True):
    __tablename__: str = "roles"

    id: int | None = Field(default=None, primary_key=True)
    role_name: str = Field(index=True, nullable=False)

    users: list["User"] = Relationship(back_populates="role")