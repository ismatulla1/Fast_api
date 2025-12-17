from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Group, Student
from schemas import GroupCreate


router = APIRouter(prefix="/groups", tags=["Groups"])


@router.post("/")
def create_group(data: GroupCreate, db: Session = Depends(get_db)):
    group = Group(title=data.title)
    db.add(group)
    db.commit()
    db.refresh(group)
    return group


@router.get("/")
def get_groups(db: Session = Depends(get_db)):
    return db.query(Group).all()

@router.post("/{group_id}/add-student/{student_id}")
def add_student(group_id: int, student_id: int, db: Session = Depends(get_db)):
    group = db.get(Group, group_id)
    student = db.get(Student, student_id)


    if not group or not student:
        raise HTTPException(404, "Topilmadi")


    group.students.append(student)
    db.commit()
    return {"msg": "Student groupga qo‘shildi"}


@router.get("/{group_id}/students")
def group_students(group_id: int, db: Session = Depends(get_db)):
    group = db.get(Group, group_id)
    if not group:
        raise HTTPException(404, "Group topilmadi")
    return group.students