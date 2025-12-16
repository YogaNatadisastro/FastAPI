from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from database.models.questions import QuestionBAI
from database.models.answers import Answers
from database.models.form import Form
from database.models.results import Result
from database.models.form_submited import FormSubmitted
from schemas.forms import SubmitBAIForm, BAIResult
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
    
    def submit_form(self, db: Session, user_id: int, data: SubmitBAIForm):
        total_score = 0
        answers_map = {
            ans.id: ans for ans in db.query(Answers).all()
        }
        submitted_rows = []

        try:
            new_form = Form(user_id=user_id)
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