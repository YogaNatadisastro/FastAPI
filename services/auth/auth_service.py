from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from core.security import verify_password, create_access_token, hash_password
from schemas.auth import UserCreate, UserLogin
from database.models.users import User
from database.models.roles import Role
from database.config.config import settings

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
    
    
    def login(self, db: Session, form_data: UserLogin):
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
