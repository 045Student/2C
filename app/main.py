from fastapi import FastAPI
from . import models
from .database import engine
from .routers import students, reports

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Performance Tracker API",
    description="An API to manage student data and their academic scores.",
    version="1.0.0",
)


app.include_router(students.router)
app.include_router(reports.router)


@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Welcome to the Student Performance Tracker API"}
