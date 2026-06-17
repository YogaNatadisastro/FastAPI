from pydantic import BaseModel


class RoleInfo(BaseModel):
    id: int
    role_name: str


class PsychologistPatientCount(BaseModel):
    user_id: int
    username: str
    email: str
    role: RoleInfo
    total_patients: int
