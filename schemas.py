from pydantic import BaseModel


class StudentCreate(BaseModel):
    name: str


class GroupCreate(BaseModel):
    title: str


class StudentOut(BaseModel):
    id: int
    name: str


class Config:
    from_attributes = True


class GroupOut(BaseModel):
    id: int
    title: str


class Config:
    from_attributes = True