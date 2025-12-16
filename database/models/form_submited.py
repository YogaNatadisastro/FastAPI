from sqlalchemy import Column, Integer, DateTime, func, ForeignKey
from sqlalchemy.orm import relationship
from database.config.config import Base

class FormSubmitted(Base):
    __tablename__ = "forms_submitted"

    id = Column(Integer, primary_key=True, index=True)
    form_id = Column(Integer, ForeignKey("forms.id"), nullable=False)
    question_bai_id = Column(Integer, ForeignKey("questions_bai.id"), nullable=False)
    answers_id = Column(Integer, ForeignKey("answers.id"), nullable=False)

    created_at = Column(DateTime, server_default=func.now())

    form = relationship("Form", back_populates="submited_forms")
    question = relationship("QuestionBAI", back_populates="submited_forms")
    answer = relationship("Answers", back_populates="submited_forms")