from fastapi import HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from core.security import verify_password, create_access_token, hash_password
from schemas.auth import Token, UserCreate, UserOut, TokenData
from database.models.users import User

class AuthService:

    def get_user_by_username(self, db: Session, username: str):
        return db.query(User).filter(User.username == username).first()
    
    def get_user_by_email(self, db: Session, email: str):
        return db.query(User).filter(User.email == email).first()
    
    def register(self, db: Session, data: UserCreate):
        if self.get_user_by_username(db, data.username):
            raise HTTPException(status_code=400, detail="Username already registered")
        
        if self.get_user_by_email(db, data.email):
            raise HTTPException(status_code=400, detail="Email already registered")
        
        new_user = User(
            username=data.username,
            email=data.email,
            password=hash_password(data.password),
            role_id=data.role_id
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    
    def login(self, db: Session, form_data: OAuth2PasswordRequestForm):
        user = (
            self.get_user_by_email(db, form_data.email)
        )

        if not user or not verify_password(form_data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect username or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        token = create_access_token({"user_id": user.id})
        return {
            "access_token": token,
            "token_type": "bearer"
        }
