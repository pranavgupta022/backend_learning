from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()

from pydantic import BaseModel

students = {
    1: {"name": "John", "age": 20, "marks": 80},
    2: {"name": "Jane", "age": 21, "marks": 85},
    3: {"name": "Jim", "age": 22, "marks": 90},
    4: {"name": "Jill", "age": 23, "marks": 95},
    5: {"name": "Jack", "age": 24, "marks": 100},
}

class Student(BaseModel):
    name: str
    age: int
    marks: float

    
@app.post("/students")
def create_student(student: Student):
    return {
        "message": "Student created successfully",
        "student": student
    }


@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    students[student_id] = {
        "name": student.name,
        "age": student.age
    }

    return {
        "message": "Student updated successfully",
        "student": students[student_id]
    }
