from pydantic import BaseModel, EmailStr
from typing import Optional
class StudentBase(BaseModel):
    name: str
    age: int
    course: str
    email: EmailStr
class StudentCreate(StudentBase):
    pass
class StudentUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    course: Optional[str] = None
    email: Optional[EmailStr] = None
class Student(StudentBase):
    id: int
    class Config:
        from_attributes = True
