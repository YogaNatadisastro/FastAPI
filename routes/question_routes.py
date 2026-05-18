from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from database.config.db import get_db
from services.forms.form_service import FormBAIService


router = APIRouter(prefix="/questions", tags=["Questions"])
form_service = FormBAIService()


@router.get("")
def get_questions(
    question_type_id: int | None = Query(default=None, ge=1),
    db: Session = Depends(get_db),
):
    try:
        if question_type_id is not None:
            return form_service.get_questions_by_type(
                db=db, question_type_id=question_type_id
            )
        return form_service.get_questions(db=db)
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Failed to fetch questions: {exc}")
