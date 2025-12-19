import os
from datetime import timedelta
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from pydantic_settings import BaseSettings

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "your_default_secret_key")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
ADMIN_ACCESS_CODE = os.getenv("ADMIN_ACCESS_CODE")
DATABASE_URL = "mysql+pymysql://app:@localhost:3306/baiDb"

engine = create_engine(
    DATABASE_URL,
    echo=True
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# class Settings(BaseSettings):
#     ADMIN_ACCESS_CODE: str

#     class Config:
#         env_file = ".env"

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()