from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from . import models, schemas


def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()


def get_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Student).offset(skip).limit(limit).all()


def search_students_by_name(db: Session, name: str):
    return db.query(models.Student).filter(models.Student.name.ilike(f"%{name}%")).all()


def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(
        name=student.name, department=student.department)
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def delete_student(db: Session, student_id: int):
    db_student = db.query(models.Student).filter(
        models.Student.id == student_id).first()
    if db_student:
        db.delete(db_student)
        db.commit()
    return db_student


def add_student_score(db: Session, score: schemas.ScoreCreate, student_id: int):

    db_score = db.query(models.Score).filter(
        models.Score.student_id == student_id,
        models.Score.subject == score.subject
    ).first()

    if db_score:
        db_score.score = score.score
    else:
        db_score = models.Score(**score.model_dump(), student_id=student_id)
        db.add(db_score)

    db.commit()
    db.refresh(db_score)
    return db_score


def get_student_average_score(db: Session, student_id: int):
    result = db.query(func.avg(models.Score.score)).filter(
        models.Score.student_id == student_id).scalar()
    return result


def get_top_scorer(db: Session, subject: str):

    max_score = db.query(func.max(models.Score.score)).filter(
        models.Score.subject.ilike(subject)).scalar()

    if max_score is None:
        return []

    # Find all students who have that maximum score in that subject
    top_scorers = db.query(models.Student).join(models.Score).filter(
        models.Score.subject.ilike(subject),
        models.Score.score == max_score
    ).all()

    return top_scorers


def get_department_average(db: Session, department: str):
    result = db.query(func.avg(models.Score.score)).join(models.Student).filter(
        models.Student.department.ilike(department)).scalar()
    return result
