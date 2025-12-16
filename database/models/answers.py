from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database.config.config import Base

class Answers(Base):
    __tablename__ = "answers"

    id = Column(Integer, primary_key=True, index=True)
    answers = Column(String(50), nullable=False)
    score = Column(Integer, nullable=False)

    submited_forms = relationship(
        "FormSubmitted",
        back_populates="answer"
    )