from pydantic import BaseModel

class StudentCreate(BaseModel):
    name : str
    age: int
    course : str

class StudentsResponse(StudentCreate):
    id : int

    class Config:
        from_atributes = True