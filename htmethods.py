
from fastapi import FastAPI, HTTPException

app = FastAPI()

# Temporary database
students = [
    {"id": 1, "name": "Nandu", "age": 22},
    {"id": 2, "name": "Shiva", "age": 25}
]


# 1. GET - Retrieve all students
@app.get("/students")
def get_students():
    return students


# 2. POST - Add a new student
@app.post("/students")
def create_student(student: dict):
    students.append(student)
    return {
        "message": "Student added successfully",
        "student": student
    }


# 3. PUT - Update student details
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: dict):
    for student in students:
        if student["id"] == student_id:
            student["name"] = updated_student["name"]
            student["age"] = updated_student["age"]
            return {
                "message": "Student updated successfully",
                "student": student
            }

    raise HTTPException(status_code=404, detail="Student not found")


# 4. DELETE - Delete a student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return {"message": "Student deleted successfully"}

    raise HTTPException(status_code=404, detail="Student not found")
