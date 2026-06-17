from typing import TYPE_CHECKING, List, Optional

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from database.models.answers import Answers
    from database.models.question_type import QuestionType

class Question(SQLModel, table=True):
    __tablename__: str = "questions"

    id: int | None = Field(default=None, primary_key=True)
    question: str = Field(index=True, nullable=False)
    sub_category: str = Field(index=True, nullable=False)
    order_number: Optional[int] = Field(nullable=False)
    question_type_id: int = Field(foreign_key="question_type.id")

    question_type: "QuestionType" = Relationship(back_populates="questions")
    answers: List["Answers"] = Relationship(back_populates="question")