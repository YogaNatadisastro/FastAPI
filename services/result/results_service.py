# from sqlalchemy.orm import Session
# from database.models.form import Form
# from utils.helper import Helper
# from fastapi import HTTPException

# class ResultBAIService:

#     response = Helper()

#     def get_result_by_form(self, db: Session, form_id: int, user_id: int | None = None
#     ):
#         query = db.query(Form).filter(Form.id == form_id)

#         if user_id is not None:
#             query = query.filter(Form.user_id == user_id)

#         form = query.first()

#         if not form:
#             raise HTTPException(status_code=404, detail="Data Not Found")
#         return self.response._build_result_response(db, form)
    

#     def get_result_by_user(self, db: Session, user_id: int):
#         forms = db.query(Form).filter(
#             Form.user_id == user_id
#         ).all()

#         if not forms: return []

#         results = []
#         for form in forms:
#             results.append(
#                 self.response._build_result_response(db, form)
#             )
#         return results
    
    
#     def get_result_all(self, db: Session):
#         forms = db.query(Form).all()

#         if not forms: return {}

#         results = []
#         for form in forms:
#             results.append(
#                 self.response._build_result_response(db, form)
#             )
        
#         return results