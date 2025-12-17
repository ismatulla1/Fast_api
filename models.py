from sqlalchemy import Table, Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


student_group = Table(
"student_group",
Base.metadata,
Column("student_id", ForeignKey("students.id"), primary_key=True),
Column("group_id", ForeignKey("groups.id"), primary_key=True)
)


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    groups = relationship("Group", secondary=student_group, back_populates="students")

    
class Group(Base):
    __tablename__ = "groups"
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)


    students = relationship("Student", secondary=student_group, back_populates="groups")
