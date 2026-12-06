from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int
    marks: float

students = {
    1: {"name": "Rahul", "age": 21},
    2: {"name": "Aman", "age": 22},
    3: {"name": "Priya", "age": 23},
    4: {"name": "Raj", "age": 24},
    5: {"name": "Rajesh", "age": 25},
    6: {"name": "Rajeshwari", "age": 26},
    7: {"name": "Rajeshwari", "age": 27},
    8: {"name": "Rajeshwari", "age": 28},
    9: {"name": "Rajeshwari", "age": 29},
    10: {"name": "Rajeshwari", "age": 30},
}


@app.get("/")
def home():
    return {"message": "Welcome to FastAPI Prashard"}

@app.get("/students")
def get_students():
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int):
    return {
        "student_id": student_id,
        "name": "Rahul"
    }

@app.get("/search")
def search_student(name: str):
    return {
        "message": f"Searching for {name}"
    }

@app.post("/students")
def create_student(student: Student):
    return {
        "message": "Student created successfully",
        "student": student
    }

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id not in students:
        return {"error": "Student not found"}

    students[student_id] = {
        "name": student.name,
        "age": student.age
    }

    return {
        "message": "Student updated successfully",
        "student": students[student_id]
    }

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        return {"error": "Student not found"}

    del students[student_id]

    return {
        "message": "Student deleted successfully"
    }
