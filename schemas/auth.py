from typing import Optional

from pydantic import BaseModel, EmailStr


class RoleSchema(BaseModel):
    id: int
    role_name: str

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    admin_code: Optional[str] = None

class UserLogin(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    role: RoleSchema
    
class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserOut
    
