from fastapi import APIRouter, Depends
from sqlmodel import Session

from database.config.db import get_session
from schemas.general import PsychologistPatientCount
from services.general.general_service import GeneralService

router = APIRouter()
general_service = GeneralService()


@router.get(
    "/psychologists/patient-counts",
    response_model=list[PsychologistPatientCount],
)
def get_psychologist_patient_counts(
    db: Session = Depends(get_session),
) -> list[PsychologistPatientCount]:
    return general_service.get_total_patients_by_psychologist(db)
