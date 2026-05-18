# from sqlalchemy.orm import Session
# from database.models.users import User
# from database.models.form import Form
# from database.models.results import Result
# from database.models.form_info import FormInfo
# from database.models.form_submited import FormSubmitted
# from services.forms.form_service import FormBAIService

# class Helper:

#     results = FormBAIService()

#     def _build_result_response(self, db: Session, form: Form):
#         result = db.query(Result).filter(
#             Result.form_id == form.id
#         ).first()

#         total_score = result.score_anxiety if result else 0
#         category = self.results.get_categories(total_score)

#         answers = db.query(FormSubmitted).filter(
#             FormSubmitted.form_id == form.id
#         ).all()

#         user = db.query(User).filter(
#             User.id == form.user_id
#         ).first()

#         form_info = db.query(FormInfo).filter(
#             FormInfo.id == form.form_info_id
#         ).first()

#         return {
#             "form_id": form.id,
#             "form_info": form_info,
#             "user": user,
#             "total_score": total_score,
#             "category": category,
#             "answers": answers
#         }
    