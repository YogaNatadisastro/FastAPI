from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database.config.config import SessionLocal
from database.config.config import get_db
from routes.auth_routes import router as auth_routes
from routes.form_routes import router as form_routes

app = FastAPI()

app.include_router(auth_routes, prefix="/auth", tags=["auth"])
app.include_router(form_routes, prefix="/forms", tags=["forms"])