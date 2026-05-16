from fastapi import APIRouter, Depends
from app.database.connection import get_db
from sqlalchemy.orm import Session
from app.schemes import students_schema
from app.services import student_services

 
userrouter = APIRouter(
    prefix="/user",
    tags = ["Userroutes"]
)

@userrouter.post("/add",response_model=students_schema.StudentsResponse)
def CreateStudent( 
    data: students_schema.StudentCreate,
    db: Session = Depends(get_db),

):
    return student_services.create_student(db, data)

@userrouter.get("/getAll",response_model=list[students_schema.StudentsResponse])
def GetAllStudent(
    db: Session = Depends(get_db)
):
    
    return student_services.getAllStudents(db)
