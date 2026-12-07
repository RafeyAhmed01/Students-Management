from sqlalchemy.orm import Session

from models.models import Student, Course


def get_students(db: Session):
    return db.query(Student).all()

def get_student(id: int, db: Session):
    student = db.query(Student).filter(Student.id == id).first()
    if student is None:
        return {"message": "Not found"}
    return student

def create_student(
    student, db: Session
):
    student = Student(
        name = student.name,
        age = student.age,
        email = student.email,
        class_name = student.class_name,
        course_id = student.course_id
    )

    try:
        db.add(student)
        db.commit()
        db.refresh(student)
        return student
    except Exception:
        db.rollback()
        raise

def update_student(id: int, new_student, db):
    student = db.query(Student).filter(Student.id == id).first()
    if not student:
        return {"message": "student not found"}

    try:
        update_data = new_student.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(student, key, value)
        db.commit()
        db.refresh(student)
        return student
    except Exception:
        db.rollback()
        raise

def delete_student(id: int, db: Session):
    student = db.query(Student).filter(Student.id == id).first()
    if not student:
        return {"message": "student not found"}

    try:
        db.delete(student)
        db.commit()
        return {"message": "student deleted successfully"}
    except Exception:
        db.rollback()
        raise

def get_courses(db: Session):
    return db.query(Course).all()

def get_course(id: int, db: Session):
    course = db.query(Course).filter(Course.id == id).first()
    if course is None:
        return {"message": "Not found"}
    return course

def create_course(
    course, db: Session
):
    course = Course(
        name = course.name,
        teacher = course.teacher
    )

    try:
        db.add(course)
        db.commit()
        db.refresh(course)
        return course
    except Exception:
        db.rollback()
        raise

def update_course(id: int, new_course, db):
    course = db.query(Course).filter(Course.id == id).first()
    if not course:
        return {"message": "course not found"}

    try:
        update_data = new_course.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(course, key, value)
        db.commit()
        db.refresh(course)
        return course
    except Exception:
        db.rollback()
        raise

def delete_course(id: int, db: Session):
    course = db.query(Course).filter(Course.id == id).first()
    if not course:
        return {"message": "course not found"}

    try:
        db.delete(course)
        db.commit()
        return {"message": "course deleted successfully"}
    except Exception:
        db.rollback()
        raise
