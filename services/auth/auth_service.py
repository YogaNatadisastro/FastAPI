from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from core.security import create_access_token, hash_password, verify_password
from database.config.config import settings
from database.models.roles import Role
from database.models.users import User
from schemas.auth import UserCreate, UserLogin


class AuthService:

    def get_user_by_username(self, db: Session, username: str) -> User | None:
        return db.execute(select(User).where(getattr(User, "username") == username)).scalar_one_or_none()
    
    def get_user_by_email(self, db: Session, email: str) -> User | None: 
        return db.execute(select(User).where(getattr(User, "email") == email)).scalar_one_or_none()

    def register(self, db: Session, data: UserCreate):
        if self.get_user_by_username(db, data.username):
            raise HTTPException(status_code=400, detail="Username already registered")
        
        if self.get_user_by_email(db, data.email):
            raise HTTPException(status_code=400, detail="Email already registered")
        
        role_name = "psychiatrist" if (data.admin_code and data.admin_code == settings.ADMIN_ACCESS_CODE) else "patient"
        role = db.execute(select(Role).where(Role.role_name == role_name)).scalar_one_or_none() # type: ignore
        
        if not role or role.id is None:
            raise HTTPException(status_code=500, detail=f"Role not found in the database")
        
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
            
        if user.id is None:
            raise HTTPException(status_code=500, detail="User instance integrity error: missing Id")
        
        if not user.role or not user.role.role_name:
            raise HTTPException(status_code=500, detail="User instance integrity error: missing assigned role")
        
        token = create_access_token(
            user_id=user.id,
            role=user.role.role_name
        )

        return {
            "access_token": token,
            "token_type": "bearer",
            "user": user
        }
