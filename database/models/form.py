from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from database.models.questions import QuestionBAI
from database.config.config import Base

class Form(Base):
    __tablename__ = "forms"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    form_info_id = Column(Integer, ForeignKey("form_info.id"), nullable=False)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())
   
    users = relationship("User", back_populates="forms")
    form_infos = relationship("FormInfo", back_populates="forms")
    submited_forms = relationship("FormSubmitted", back_populates="form")
    results = relationship("Result", back_populates="form")