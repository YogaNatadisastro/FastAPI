from sqlmodel import SQLModel

from database.models.users import User
from database.models.roles import Role
from database.models.assessment_session import AssessmentSession
from database.models.assessment import Assessment
from database.models.question_type import QuestionType
from database.models.question import Question
from database.models.answers import Answers
from database.models.assessment_result import AssessmentResult
from database.models.patient_info import PatientInfo


Base = SQLModel