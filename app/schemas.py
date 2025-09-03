from pydantic import BaseModel
from typing import List, Optional


class ScoreBase(BaseModel):
    subject: str
    score: float


class ScoreCreate(ScoreBase):
    pass


class Score(ScoreBase):
    id: int
    student_id: int

    class Config:
        from_attributes = True


class StudentBase(BaseModel):
    name: str
    department: str


class StudentCreate(StudentBase):
    pass


class Student(StudentBase):
    id: int
    scores: List[Score] = []

    class Config:
        from_attributes = True
