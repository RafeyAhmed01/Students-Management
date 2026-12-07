from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, status
from sqlalchemy.orm import Session

from data.database import get_db
from data.init_db import init_db
from models.pydantic_models import CourseCreate, StudentCreate, StudentResponse
from services.student_service import (
    create_course,
    create_student,
    delete_course,
    delete_student,
    get_course,
    get_courses,
    get_student,
    get_students,
    update_course,
    update_student,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/")
def root():
    return {"Hello": "Everyone"}


@app.get("/students")
def students(db: Session = Depends(get_db)):
    return get_students(db)

@app.get("/students/{id}")
def student(id: int, db: Session = Depends(get_db)):
    return get_student(id, db)

@app.post("/students", status_code=status.HTTP_201_CREATED)
def add_student(new_student: StudentCreate, db: Session = Depends(get_db)):
    return create_student(new_student, db)

@app.put("/students/{id}")
def replace_student(id: int, new_student: StudentCreate, db: Session = Depends(get_db)):
    return update_student(id, new_student, db)

@app.delete("/students/{id}")
def remove_student(id: int, db: Session = Depends(get_db)):
    return delete_student(id, db)

#

@app.get("/courses")
def courses(db: Session = Depends(get_db)):
    return get_courses(db)

@app.get("/courses/{id}")
def course(id: int, db: Session = Depends(get_db)):
    return get_course(id, db)

@app.post("/courses", status_code=status.HTTP_201_CREATED)
def add_course(new_course: CourseCreate, db: Session = Depends(get_db)):
    return create_course(new_course, db)

@app.put("/courses/{id}")
def replace_course(id: int, new_course: CourseCreate, db: Session = Depends(get_db)):
    return update_course(id, new_course, db)

@app.delete("/courses/{id}")
def remove_course(id: int, db: Session = Depends(get_db)):
    return delete_course(id, db)
