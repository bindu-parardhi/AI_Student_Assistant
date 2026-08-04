from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to Student CRUD API"
    }


def test_create_student():
    response = client.post(
        "/student",
        json={
            "id": 1,
            "name": "Bindu",
            "age": 24,
            "city": "Hyderabad"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Student Added Successfully"


def test_get_students():
    response = client.get("/students")

    assert response.status_code == 200

    students = response.json()["students"]

    assert len(students) >= 1
    assert any(student["name"] == "Bindu" for student in students)


def test_update_student():
    response = client.put(
        "/student/1",
        json={
            "id": 1,
            "name": "Bindu Updated",
            "age": 25,
            "city": "Bangalore"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Student Updated Successfully"


def test_verify_updated_student():
    response = client.get("/students")

    students = response.json()["students"]

    student = next(s for s in students if s["id"] == 1)

    assert student["name"] == "Bindu Updated"
    assert student["age"] == 25
    assert student["city"] == "Bangalore"


def test_delete_student():
    response = client.delete("/student/1")

    assert response.status_code == 200
    assert response.json()["message"] == "Student Deleted Successfully"


def test_verify_student_deleted():
    response = client.get("/students")

    students = response.json()["students"]

    assert all(student["id"] != 1 for student in students)