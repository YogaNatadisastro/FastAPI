from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from database.models.questions import QuestionBAI
from database.models.answers import Answers
from database.models.form import Form
from database.models.form_info import FormInfo
from database.models.results import Result
from database.models.form_submited import FormSubmitted
from schemas.forms import SubmitBAIForm, BAIResult, SubmitInfoForm
from fastapi import HTTPException

class FormBAIService:

    def get_questions(self, db: Session):
        questions = db.query(QuestionBAI).all()
        return questions
    
    def get_categories(self, score: int) -> str:
        if score <= 7:
            return "Minimal Anxiety"
        elif score <= 15:
            return "Mild Anxiety"
        elif score <= 25: 
            return "Moderate Anxiety"
        else:
            return "Severe Anxiety"
        
    def submit_info(self, db: Session, data: SubmitInfoForm):
        if not data.patinet_name:
            raise HTTPException(status_code=400, detail="Patient name is required")
        
        if not data.age:
            raise HTTPException(status_code=400, detail="Age is required")
        
        new_info = FormInfo(
            patinet_name=data.patinet_name,
            age=data.age
        )

        try:
            db.add(new_info)
            db.commit()
            db.refresh(new_info)
        except SQLAlchemyError as e:
            db.rollback()
            raise HTTPException(status_code=500, detail=str(e))
        
        return new_info

    def submit_form(self, db: Session, form_info_id: int, user_id: int, data: SubmitBAIForm):
        form_info = db.query(FormInfo).get(form_info_id)
        if not form_info:
            return HTTPException(status_code=404, detail="FormInfo not found")

        total_score = 0
        answers_map = {
            ans.id: ans for ans in db.query(Answers).all()
        }
        submitted_rows = []

        try:
            new_form = Form(form_info_id=form_info_id, user_id=user_id)
            db.add(new_form)
            db.flush()

            for item in data.answers:
                question = db.query(QuestionBAI).filter(QuestionBAI.id == item.question_bai_id).first()
                if not question:
                    raise HTTPException(status_code=404, detail=f"Question {item.question_bai_id} not found")
                
                answers = answers_map.get(item.answers_id)
                if not answers:
                    raise HTTPException(status_code=404,detail=f"Answer {item.answers_id} not found")
                
                total_score += answers.score

                submitted_rows.append(FormSubmitted(
                    form_id=new_form.id,
                    question_bai_id=item.question_bai_id,
                    answers_id=item.answers_id
                ))
            
            if submitted_rows:
                db.add_all(submitted_rows)

            new_result = Result(
                form_id=new_form.id,
                user_id=user_id,
                score_anxiety=total_score
            )
            db.add(new_result)
            db.commit()
            db.refresh(new_result)
        
        except Exception:
            db.rollback()
            raise
        except SQLAlchemyError as e:
            db.rollback()
            raise HTTPException(status_code=500, detail=str(e))
        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=500, detail=str(e))
        
        category = self.get_categories(total_score)
        return BAIResult(total_score=total_score, category=category)
    
