from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from database.config.db import get_session
from services.auth.auth_service import AuthService
from services.forms.form_service import FormBAIService
from core.security import decode_token


router = APIRouter(prefix="/bai", tags=["BAI"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")
form_bai_service = FormBAIService()
auth = AuthService()

@router.get("/questions")
def get_bai_questions(db: Session = Depends(get_session)):
    try:
        return form_bai_service.get_questions(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
# @router.post("/form-info")
# def submit_form_info(
#     data: SubmitInfoForm,
#     admin: User = Depends(AuthService.require_admin),
#     db: Session = Depends(get_session)
# ): 
#     return FormBAIService().submit_info(db, data)
    
# @router.post("/submit", response_model=BAIResult)
# def submit_bai_form(
#     form_info_id: int,
#     data: SubmitBAIForm,
#     token: tuple = Depends(AuthService.get_current_user),
#     db: Session = Depends(get_session)
# ):
#     user, role = token

#     if not user or not user.id:
#         raise HTTPException(
#             status_code=401, detail="Invalid authentication token"
#         )

#     return form_bai_service.submit_form(
#         db=db,
#         user_id=user.id,
#         form_info_id=form_info_id,
#         data=data
#     )

# @router.get("/result", response_model=Union[BAIFormResult, List[BAIFormResult]])
# def get_bai_result(
#     form_id: Optional[int] = Query(default=None),
#     user_id: Optional[int] = Query(default=None),
#     token: tuple = Depends(AuthService.get_current_user),
#     db: Session = Depends(get_session)
# ):
#     user, role = token
#     token_user_id = user.id

#     if form_id is None and user_id is None:
#         raise HTTPException(status_code=400, detail="form_id or user")
    
#     if user_id is not None and user_id != token_user_id:
#         raise HTTPException(status_code=403, detail="Forbidden access")
    
#     if form_id is not None:
#         return result_bai_service.get_result_by_form(
#             db=db,
#             form_id=form_id,
#             user_id=user_id or token_user_id
#         )
#     return result_bai_service.get_result_by_user(db, user_id)


# @router.get("/result/all", response_model=List[BAIFormResult])
# def get_result_all(
#     current: tuple = Depends(AuthService.get_current_user),
#     db: Session = Depends(get_session)
# ):
#     user, role = current
#     return result_bai_service.get_result_all(db)
    