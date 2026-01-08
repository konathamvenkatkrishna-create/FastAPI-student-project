from fastapi import APIRouter, Depends
from pydantic import EmailStr
from sqlalchemy.orm import Session
from database import session
import db_model
from schemas import StudentCreate, StudentUpdate, Student
router = APIRouter(prefix="/students", tags=["students"])
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
@router.get("", response_model=list[Student])
def get_students(db: Session = Depends(get_db)):
    students = db.query(db_model.Student).all()
    return students
@router.get("/{id}", response_model=Student)
def get_student_by_id(id: int, db: Session = Depends(get_db)):
    student = db.query(db_model.Student).filter(db_model.Student.id == id).first()
    if student:
        return student
    return {"message": "Student not found"}
@router.post("/", response_model=Student)
def add_student(name: str, age: int, course: str, email: EmailStr, db: Session = Depends(get_db)):
    new_student = db_model.Student(name=name, age=age, course=course, email=email)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student
@router.put("/{id}")
def update_student(id: int, student: StudentUpdate, db: Session = Depends(get_db)):
    db_student = db.query(db_model.Student).filter(db_model.Student.id == id).first()
    if not db_student:
        return {"message": "Student not found"}
    update_data = student.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_student, key, value)
    db.commit()
    db.refresh(db_student)
    return {"message": "Student updated", "student": db_student}
@router.patch("/{id}")
def patch_student(id: int, student: StudentUpdate, db: Session = Depends(get_db)):
    db_student = db.query(db_model.Student).filter(db_model.Student.id == id).first()
    if not db_student:
        return {"message": "Student not found"}
    update_data = student.model_dump(exclude_unset=True)
    if not update_data:
        return {"message": "No fields provided to update"}
    for key, value in update_data.items():
        setattr(db_student, key, value)
    db.commit()
    db.refresh(db_student)
    return {"message": "Student patched successfully", "student": db_student}
@router.delete("/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):
    student = db.query(db_model.Student).filter(db_model.Student.id == id).first()
    if not student:
        return {"message": "Student not found"}
    db.delete(student)
    db.commit()
    return {"message": "Student deleted", "Deleted_student": student}
