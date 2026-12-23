
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Student model
class Student(BaseModel):
    student_id: int
    name: str
    department: str
    year: int
    email: str

# Student records
students = [
    Student(student_id=101, name="Angelin", department="IT", year=2026, email="angelin7@gmail.com"),
    Student(student_id=102, name="Anandh", department="IT", year=2026, email="anandh6@gmail.com"),
    Student(student_id=103, name="Visha", department="IT", year=2026, email="visha5@gmail.com"),
    Student(student_id=104, name="Akshaya", department="CSE", year=2026, email="akshaya4@gmail.com")
]

# POST API - Add new student
@app.post("/student")
def add_student(student: Student):

    for s in students:
        if s.student_id == student.student_id:
            raise HTTPException(status_code=400, detail="Student already exists")

    students.append(student)

    return {
        "message": "Student added successfully",
        "student": student
    }

# GET API - Display all students
@app.get("/student")
def get_details():
    return students

# GET API - Display one student
@app.get("/student/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student.student_id == student_id:
            return student

    raise HTTPException(status_code=404, detail="Student not found")

# PUT API - Update student details
@app.put("/student/{student_id}")
def update_student(student_id: int, updated_student: Student):

    for index, student in enumerate(students):
        if student.student_id == student_id:

            if updated_student.student_id != student_id:
                raise HTTPException(status_code=400, detail="Student ID cannot be changed")

            students[index] = updated_student

            return {
                "message": "Student updated successfully",
                "student": updated_student
            }

    raise HTTPException(status_code=404, detail="Student not found")

# DELETE API - Delete student
@app.delete("/student/{student_id}")
def delete_student(student_id: int):

    for student in students:
        if student.student_id == student_id:
            students.remove(student)

            return {
                "message": "Student deleted successfully",
                "student_id": student_id
            }

    raise HTTPException(status_code=404, detail="Student not found")
