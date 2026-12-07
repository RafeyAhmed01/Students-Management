from pydantic import BaseModel, Field


class StudentCreate(BaseModel):
    name: str | None = None
    age: int | None = Field(default=None, gt=0)
    email: str | None = None
    class_name: str
    course_id: int | None = Field(default=None, gt=0)

class StudentResponse(StudentCreate):
    id: int

class CourseCreate(BaseModel):
    name: str | None = None
    teacher: str | None = None

class CourseResponse(CourseCreate):
    id: int
