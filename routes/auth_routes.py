from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt, JWTError

from services.auth.auth_service import AuthService
from schemas.auth import Token, UserCreate, UserOut, TokenData, UserLogin
from database.config.config import SECRET_KEY, ALGORITHM, get_db
from database.models.users import User

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

auth_service = AuthService()

#Register
@router.post("/register", response_model=UserOut)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    user = auth_service.register(db, user_data)
    db.refresh(user)
    return user

@router.post("/login", response_model=Token)
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    return auth_service.login(db, user_data)