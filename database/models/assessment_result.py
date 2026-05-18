from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from database.models.assessment import Assessment

class AssessmentResult(SQLModel, table=True):
    __tablename__ = "assessment_results"

    id: int | None = Field(default=None, primary_key=True)
    assessment_id: int = Field(foreign_key="assessments.id")
    total_score: int = Field(nullable=False)
    interpretation: str = Field(nullable=False)
    sub_score_a: Optional[int] = Field(default=None)
    sub_score_b: Optional[int] = Field(default=None)

    assessment: "Assessment" = Relationship(back_populates="assessment_result")