from datetime import date, datetime
from typing import List

from fastapi import HTTPException
from sqlalchemy import desc, select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from database.models.answers import Answers
from database.models.assessment import Assessment
from database.models.assessment_result import AssessmentResult
from database.models.assessment_session import AssessmentSession
from database.models.patient_info import PatientInfo as PatientInfoModel
from database.models.question import Question
from database.models.users import User
from schemas.forms import AnswerInput, PatientInfoInput


class FormBAIService:

    def _query_questions(self, db: Session, question_type_id: int | None = None):
        stmt = select(Question)
        if question_type_id is not None:
            stmt = stmt.where(Question.question_type_id == question_type_id) # type: ignore
        
        stmt = stmt.order_by(Question.order_number) # type: ignore
        questions = list(db.execute(stmt).scalars().all())
        
        if not questions:
            detail = (
                f"Questions not found for question_type_id={question_type_id}"
                if question_type_id is not None
                else "Questions not found"
            )
            raise HTTPException(status_code=404, detail=detail)
        return questions

    def get_questions_by_type(self, db: Session, question_type_id: int):
        return self._query_questions(db=db, question_type_id=question_type_id)

    def get_questions(self, db: Session):
        return self._query_questions(db=db)
    

    def get_gad_category(self, score: int) -> str:
        if score <= 4:
            return "Minimal Anxiety"
        elif score <= 9:
            return "Mild Anxiety"
        elif score <= 14: 
            return "Moderate Anxiety"
        else:
            return "Severe Anxiety"
        

    def get_hads_category(self, score: int) -> str:
        if score <= 7:
            return "Normal"
        elif score <= 10:
            return "Borderline Abnormal"
        else:
            return "Abnormal"
        

    def start_session(
        self, db: Session, user_id: int, patient_data: PatientInfoInput
    ) -> AssessmentSession:
        try:
            user = db.get(User, user_id)
            if not user:
                raise HTTPException(status_code=404, detail="User not found")

            birth_date = patient_data.birth_date
            if isinstance(birth_date, str):
                birth_date = date.fromisoformat(birth_date)

            now = datetime.utcnow()
            session = AssessmentSession(
                user_id=user_id,
                status="in_progress",
                started_at=now,
            )
            db.add(session)
            db.flush()
            
            if session.id is None: 
                raise HTTPException(status_code=500, detail="Failed to allocate session Id")

            patient_info = PatientInfoModel(
                assessment_session_id=session.id,
                name=patient_data.name,
                birth_date=birth_date,
                gender=patient_data.gender,
                contact=patient_data.contact,
                created_at=now,
            )
            db.add(patient_info)
            db.commit()
            db.refresh(session)
            return session
        except HTTPException:
            raise
        except SQLAlchemyError as e:
            db.rollback()
            raise HTTPException(status_code=500, detail=f"Failed to start session: {str(e)}")
        

    def submit_gad7(self, db: Session, session_id: int, answers: List[AnswerInput]) -> Assessment:
        try:
            session = db.get(AssessmentSession, session_id)
            if not session:
                raise HTTPException(status_code=404, detail="Session not found")
            if session.status != "in_progress":
                raise HTTPException(status_code=400, detail="Session is not active")
            
            assessment = Assessment(
                assessment_session_id=session_id,
                question_type_id=1,
                created_at=datetime.utcnow()
            )
            db.add(assessment)
            db.flush()
            
            if assessment.id is None:
                raise HTTPException(status_code=500, detail="Failed to allocate assessment Id")

            for answer_input in answers:
                answer = Answers (
                    assessment_id=assessment.id,
                    question_id=answer_input.question_id,
                    score_value=answer_input.score_value
                )
                db.add(answer)
            
            total_score = sum(a.score_value for a in answers)
            result = AssessmentResult(
                assessment_id=assessment.id,
                total_score=total_score,
                interpretation=self.get_gad_category(total_score),
                sub_score_a=None,
                sub_score_b=None
            )
            db.add(result)
            db.commit()
            db.refresh(assessment)
            return assessment
        except HTTPException:
            raise
        except SQLAlchemyError as e:
            db.rollback()
            raise HTTPException(status_code=500, detail=f"Failed to submit GAD-7: {str(e)}")
        

    def submit_hads(self, db: Session, session_id: int, answers: List[AnswerInput]) -> Assessment:
        try:
            session = db.get(AssessmentSession, session_id)
            if not session:
                raise HTTPException(status_code=404, detail="Session not found")
            if session.status != "in_progress":
                raise HTTPException(status_code=400, detail="Session is not active")
            
            assessment = Assessment(
                assessment_session_id=session_id,
                question_type_id=2,
                created_at=datetime.utcnow()
            )
            db.add(assessment)
            db.flush()
            
            if assessment.id is None:
                raise HTTPException(status_code=500, detail="Failed to allocate assessment Id")

            anxiety_score = 0
            depression_score = 0

            for answer_input in answers:
                question = db.get(Question, answer_input.question_id)
                if not question:
                    raise HTTPException(status_code=404, detail=f"Question id {answer_input.question_id} not found")
                
                answer = Answers (
                    assessment_id=assessment.id,
                    question_id=answer_input.question_id,
                    score_value=answer_input.score_value
                )
                db.add(answer)

                if question.sub_category == "Anxiety":
                    anxiety_score += answer_input.score_value
                elif question.sub_category == "Depression":
                    depression_score += answer_input.score_value
            
            interpretation = (
                f"Anxiety: {self.get_hads_category(anxiety_score)} |"
                f"Depression: {self.get_hads_category(depression_score)}"
            )

            result = AssessmentResult(
                assessment_id=assessment.id,
                total_score=anxiety_score + depression_score,
                interpretation=interpretation,
                sub_score_a=anxiety_score,
                sub_score_b=depression_score
            )
            db.add(result)

            session.status = "completed"
            session.completed_at = datetime.utcnow()

            db.commit()
            db.refresh(assessment)
            return assessment
        
        except HTTPException:
            raise
        except SQLAlchemyError as e:
            db.rollback()
            raise HTTPException(status_code=500, detail=f"Failed to submit HADS: {str(e)}")
        

    def get_session_result(self, db: Session, session_id: int):
        assessments = db.execute (
            select(Assessment).where(Assessment.assessment_session_id == session_id) # type: ignore
        ).scalars().all()
        
        if not assessments:
            raise HTTPException(status_code=404, detail="No results found for this session")
        
        response = {"session_id": session_id, "gad7_result": None, "hads_result": None}

        for assessment in assessments:
            result = db.execute(
                select(AssessmentResult).where(AssessmentResult.assessment_id == assessment.id) # type: ignore
            ).scalars().first()
            
            if not result:
                continue

            if assessment.question_type_id == 1:
                response["gad7_result"] = {
                    "total_score": result.total_score,
                    "interpretation": result.interpretation
                }
            elif assessment.question_type_id == 2:
                response["hads_result"] = {
                    "total_score": result.total_score,
                    "anxiety_score": result.sub_score_a,
                    "depression_score": result.sub_score_b,
                    "interpretation": result.interpretation
                }

        return response


    def get_user_results(self, db: Session, user_id: int):
        user = db.get(User, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        sessions = db.execute(
            select(AssessmentSession)
            .where(AssessmentSession.user_id == user_id) # type: ignore
            .order_by(desc(AssessmentSession.id)) # type: ignore
        ).scalars().all()
        
        if not sessions:
            raise HTTPException(status_code=404, detail="No assessment sessions found for this user")

        results = []
        for session in sessions:
            assessments = db.execute(
                select(Assessment)
                .where(Assessment.assessment_session_id == session.id) # type: ignore
            ).scalars().all()
            if not assessments:
                continue

            session_result = {"session_id": session.id, "gad7_result": None, "hads_result": None}
            for assessment in assessments:
                result = db.execute(
                    select(AssessmentResult).where(AssessmentResult.assessment_id == assessment.id) # type: ignore
                ).scalars().first()
                if not result:
                    continue

                if assessment.question_type_id == 1:
                    session_result["gad7_result"] = {
                        "total_score": result.total_score,
                        "interpretation": result.interpretation
                    }
                elif assessment.question_type_id == 2:
                    session_result["hads_result"] = {
                        "total_score": result.total_score,
                        "anxiety_score": result.sub_score_a,
                        "depression_score": result.sub_score_b,
                        "interpretation": result.interpretation
                    }

            if session_result["gad7_result"] is not None or session_result["hads_result"] is not None:
                results.append(session_result)

        if not results:
            raise HTTPException(status_code=404, detail="No results found for this user")

        return {"user_id": user_id, "results": results}
