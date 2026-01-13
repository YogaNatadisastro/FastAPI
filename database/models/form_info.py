from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, func
from datetime import datetime, date
from sqlalchemy.orm import relationship
from database.models.form import Form
from database.config.config import Base

class FormInfo(Base):
    __tablename__ = "form_info"

    id = Column(Integer, primary_key=True)
    patinet_name = Column(String(100), nullable=False)
    age = Column(String(50), nullable=False)

    forms = relationship("Form", back_populates="form_infos")