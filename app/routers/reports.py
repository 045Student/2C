from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import crud, schemas
from ..database import get_db

router = APIRouter(
    tags=["Reports"]
)


@router.get("/students/top-scorer/{subject}", response_model=List[schemas.Student])
def get_top_scorer_by_subject(subject: str, db: Session = Depends(get_db)):
    top_scorers = crud.get_top_scorer(db, subject=subject)
    if not top_scorers:
        raise HTTPException(
            status_code=404, detail=f"No scores found for subject '{subject}'")
    return top_scorers


@router.get("/departments/{department}/average-score/")
def get_department_average_score(department: str, db: Session = Depends(get_db)):
    average = crud.get_department_average(db, department=department)
    if average is None:
        raise HTTPException(
            status_code=404, detail=f"No scores found for department '{department}' or department does not exist.")
    return {"department": department, "average_score": round(average, 2)}
