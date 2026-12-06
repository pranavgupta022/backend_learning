
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy import create_engine, String, Integer, Float, select
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    sessionmaker,
    Session
)
from pydantic import BaseModel


# ==================================================
# 2. FASTAPI APPLICATION
# ==================================================

app = FastAPI()


# ==================================================
# 3. DATABASE CONFIGURATION
# ==================================================

DATABASE_URL = "sqlite:///../students.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


# ==================================================
# 4. DATABASE BASE CLASS
# ==================================================

class Base(DeclarativeBase):
    pass


# ==================================================
# 5. SQLALCHEMY DATABASE MODEL
# ==================================================

class StudentDB(Base):

    __tablename__ = "students"

    id: Mapped[int] = mapped_column(Integer(),primary_key=True,index=True)
    name: Mapped[str] = mapped_column(String(100))
    age: Mapped[int] = mapped_column(Integer)
    marks: Mapped[float] = mapped_column(Float)


# ==================================================
# 6. CREATE DATABASE TABLES
# ==================================================

Base.metadata.create_all(bind=engine)


# ==================================================
# 7. DATABASE SESSION DEPENDENCY
# ==================================================


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

# ==================================================
# 8. PYDANTIC REQUEST AND RESPONSE SCHEMAS
# ==================================================

class StudentCreate(BaseModel):

    name: str
    age: int
    marks: float


class StudentResponse(BaseModel):

    id: int
    name: str
    age: int
    marks: float

    model_config = {"from_attributes": True}


# ==================================================
# 9. POST API - CREATE STUDENT
# ==================================================

@app.post(
    "/students",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):

    new_student = StudentDB(
        name=student.name,
        age=student.age,
        marks=student.marks
    )

    db.add(new_student)

    db.commit()

    db.refresh(new_student)

    return new_student


# ==================================================
# 10. GET API - FETCH ALL STUDENTS
# ==================================================

@app.get(
    "/students",
    response_model=list[StudentResponse]
)
def get_students(
    db: Session = Depends(get_db)
):

    query = select(StudentDB)

    students = db.scalars(query).all()

    return students


# ==================================================
# 11. GET API - FETCH STUDENT BY ID
# ==================================================

@app.get(
    "/students/{student_id}",
    response_model=StudentResponse
)
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.get(StudentDB, student_id)

    if student is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return student


# ==================================================
# 12. PUT API - UPDATE STUDENT
# ==================================================

@app.put(
    "/students/{student_id}",
    response_model=StudentResponse
)
def update_student(
    student_id: int,
    student: StudentCreate,
    db: Session = Depends(get_db)
):

    existing_student = db.get(StudentDB, student_id)

    if existing_student is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    existing_student.name = student.name

    existing_student.age = student.age

    existing_student.marks = student.marks

    db.commit()

    db.refresh(existing_student)

    return existing_student


# ==================================================
# 13. DELETE API - DELETE STUDENT
# ==================================================

@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.get(StudentDB, student_id)

    if student is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    db.delete(student)

    db.commit()

    return {
        "message": "Student deleted successfully"
    }


# CRUD - Create, Read, Update, Delete