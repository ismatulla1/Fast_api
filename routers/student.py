from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Student
from schemas import StudentCreate


router = APIRouter(prefix="/students", tags=["Students"])


@router.post("/")
def create_student(data: StudentCreate, db: Session = Depends(get_db)):
    student = Student(name=data.name)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


@router.get("/")
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()

@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(404, "Student topilmadi")
        db.delete(student)
        db.commit()
        return {"msg": "Student o‘chirildi"}