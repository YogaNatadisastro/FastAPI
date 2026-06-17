from sqlalchemy.orm import Session
from sqlmodel import func, inspect, select

from database.models.assessment_session import AssessmentSession
from database.models.patient_info import PatientInfo
from database.models.roles import Role
from database.models.users import User
from schemas.general import PsychologistPatientCount, RoleInfo


class GeneralService:
    PSYCHIATRIST_ROLE_NAME = "psychiatrist"

    def get_total_patients_by_psychologist(
        self, db: Session
    ) -> list[PsychologistPatientCount]:
        
        user_table = inspect(User).local_table.c
        role_table = inspect(Role).local_table.c
        session_table = inspect(AssessmentSession).local_table.c
        patient_info_table = inspect(PatientInfo).local_table.c

        statement = (
            select( # type: ignore
                user_table.id.label("user_id"),
                user_table.username,
                user_table.email,
                role_table.id.label("role_id"),
                role_table.role_name,
                func.count(patient_info_table.id).label("total_patients"),
            )
            .join(Role, user_table.role_id == role_table.id)
            .where(role_table.role_name == self.PSYCHIATRIST_ROLE_NAME)
            .join(
                AssessmentSession,
                user_table.id == session_table.user_id,
                isouter=True,
            )
            .join(
                PatientInfo,
                session_table.id == patient_info_table.assessment_session_id,
                isouter=True,
            )
            .group_by(
                user_table.id,
                user_table.username,
                user_table.email,
                role_table.id,
                role_table.role_name,
            )
            .order_by(func.count(patient_info_table.id).desc())
        )

        rows = db.execute(statement).all()
        return [
            PsychologistPatientCount(
                user_id=int(row.user_id),
                username=str(row.username),
                email=str(row.email),
                role=RoleInfo(id=int(row.role_id), role_name=str(row.role_name)),
                total_patients=int(row.total_patients) or 0,
            )
            for row in rows
        ]
