from pydantic import BaseModel, EmailStr
from typing import Optional


class RoleSchema(BaseModel):
    id: int
    role_name: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    user_id: Optional[int] = None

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
    email: EmailStr
    role: RoleSchema

class UserInfo(BaseModel):
    user: UserOut
    token: Token
    role: RoleSchema

    class Config:
        orm_mode = True