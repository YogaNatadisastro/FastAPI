from fastapi import APIRouter, Depends
from sqlmodel import Session

from database.config.db import get_session
from schemas.auth import Token, UserCreate, UserLogin, UserOut
from services.auth.auth_service import AuthService

router = APIRouter()
auth_service = AuthService()

#Register
@router.post("/register", response_model=UserOut)
def register(user_data: UserCreate, db: Session = Depends(get_session)):
    user = auth_service.register(db, user_data)
    db.refresh(user)
    return user

@router.post("/login", response_model=Token)
def login(user_data: UserLogin, db: Session = Depends(get_session)):
    return auth_service.login(db, user_data)