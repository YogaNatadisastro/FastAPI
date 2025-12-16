from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database.config.config import Base

class QuestionBAI(Base):
    __tablename__ = "questions_bai"

    id = Column(Integer, primary_key=True, index=True)
    questions_text = Column(String(100), nullable=False)

    submited_forms = relationship(
        "FormSubmitted",
        back_populates="question"
    )