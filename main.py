from fastapi import FastAPI
from routes.auth_routes import router as auth_routes
from routes.assessment_routes import router as assessment_routes
from routes.question_routes import router as question_routes
from routes.general_routes import router as general_routes

app = FastAPI()

app.include_router(auth_routes, prefix="/auth", tags=["auth"])
app.include_router(assessment_routes)
app.include_router(question_routes, prefix="/bai", tags=["bai"])
app.include_router(general_routes, prefix="/general", tags=["general"])