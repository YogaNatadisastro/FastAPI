from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from database.models import AssessmentSession
from database.models.assessment_result import AssessmentResult
from database.models.patient_info import PatientInfo
from database.models.users import User
from fastapi import HTTPException
from datetime import datetime, date
from typing import List
from schemas.forms import PatientInfoInput

# class ResultBAIService