from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from .. import crud, schemas, models
from ..database import get_db

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.post("/", response_model=schemas.Student, status_code=status.HTTP_201_CREATED)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return crud.create_student(db=db, student=student)


@router.get("/", response_model=List[schemas.Student])
def read_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    students = crud.get_students(db, skip=skip, limit=limit)
    return students


@router.get("/search/", response_model=List[schemas.Student])
def search_students(name: str, db: Session = Depends(get_db)):
    students = crud.search_students_by_name(db, name=name)
    if not students:
        raise HTTPException(
            status_code=404, detail="No students found with that name")
    return students


@router.get("/{student_id}", response_model=schemas.Student)
def read_student(student_id: int, db: Session = Depends(get_db)):
    db_student = crud.get_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student


@router.delete("/{student_id}", response_model=schemas.Student)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    db_student = crud.delete_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return db_student


@router.post("/{student_id}/scores/", response_model=schemas.Score)
def create_score_for_student(student_id: int, score: schemas.ScoreCreate, db: Session = Depends(get_db)):
    db_student = crud.get_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return crud.add_student_score(db=db, score=score, student_id=student_id)


@router.get("/{student_id}/average-score/")
def get_average_score(student_id: int, db: Session = Depends(get_db)):
    db_student = crud.get_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    average = crud.get_student_average_score(db, student_id=student_id)
    if average is None:
        return {"student_id": student_id, "average_score": None, "message": "No scores available for this student."}
    return {"student_id": student_id, "average_score": round(average, 2)}
