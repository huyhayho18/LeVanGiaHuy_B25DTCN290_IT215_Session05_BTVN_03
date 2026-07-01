from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int

@app.post("/registrations", status_code=201)
def create_registration(registration: RegistrationCreate):
    student_found = None
    for s in students:
        if s["id"] == registration.student_id:
            student_found = s
    if student_found is None:
        return {
                "detail": "Student not found"
            }

    course_found = None
    for c in courses:
        if c["id"] == registration.course_id:
            course_found = c
    if course_found is None:
        return {
            "detail": "Course not found"
        }
    for r in registrations:
        if r["student_id"] == registration.student_id and r["course_id"] == registration.course_id:
            return {
                "detail": "Student already registered this course"
            }
    current_count = 0
    for r in registrations:
        if r["course_id"] == registration.course_id:
            current_count += 1
    if current_count >= course_found["capacity"]:
        return{
            "detail": "Course is full"
        }

    new_id = len(registrations) + 1
    new_registration = {
        "id": new_id,
        "student_id": registration.student_id,
        "course_id": registration.course_id
    }
    registrations.append(new_registration)

    return {
        "message": "Đăng ký khóa học thành công",
        "data": new_registration
    }


@app.get("/registrations")
def get_registrations():
    return {
        "message": "Lấy danh sách đăng ký thành công",
        "data": registrations
    }