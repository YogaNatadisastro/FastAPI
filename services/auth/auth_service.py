from fastapi import HTTPException, status, Depends, Header
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from core.security import verify_password, create_access_token, hash_password, decode_token
from schemas.auth import Token, UserCreate, UserOut, TokenData
from database.models.users import User
from database.models.roles import Role
from database.config.config import settings
from database.config.db import get_session

class AuthService:

    def get_current_user(authorization: str = Header(...), db: Session = Depends(get_session)):
        try:
            scheme, token = authorization.split()
            if scheme.lower() != "bearer":
                raise HTTPException(status_code=401, detail="Invalid Auth scheme")
        except ValueError:
            raise HTTPException(status_code=401, detail="Invalid Auth header")
        
        try:
            payload = decode_token(token)
        except Exception:
            raise HTTPException(status_code=401, detail="Invalid Token")

        user_id = payload.get("sub")
        role = payload.get("role")
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token")
        
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=401, detail="User not found")
        
        return user, role
    
    
    def require_admin(current=Depends(get_current_user)):
        user, role = current

        if role != "admin":
            raise HTTPException(
                status_code=403,
                detail="Admin access required"
            )
        return user


    def get_user_by_username(self, db: Session, username: str):
        return db.query(User).filter(User.username == username).first()
    
    
    def get_user_by_email(self, db: Session, email: str):
        return db.query(User).filter(User.email == email).first()
    
    
    def register(self, db: Session, data: UserCreate):
        if self.get_user_by_username(db, data.username):
            raise HTTPException(status_code=400, detail="Username already registered")
        
        if self.get_user_by_email(db, data.email):
            raise HTTPException(status_code=400, detail="Email already registered")
        
        if data.admin_code and data.admin_code == settings.ADMIN_ACCESS_CODE:
            role = db.query(Role).filter(Role.role_name == "psychiatrist").first()
        else:
            role = db.query(Role).filter(Role.role_name == "patient").first()

        if not role:
            raise HTTPException(status_code=500, detail="Role not configured")
        
        new_user = User(
            username=data.username,
            email=data.email,
            password=hash_password(data.password),
            role_id=role.id
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    
    
    def login(self, db: Session, form_data: OAuth2PasswordRequestForm):
        user = self.get_user_by_username(db, form_data.username)

        if not user or not verify_password(form_data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect username or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        token = create_access_token(
            user_id=user.id,
            role=user.role.role_name
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }
