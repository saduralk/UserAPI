import pytest
from fastapi.testclient import TestClient
from main import app
from data import users

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_users():
    users.clear()

    users.extend([        
        {"id": 1, "name": "Alice", "age": 25, "role": "admin"},
        {"id": 2, "name": "Bob", "age": 31, "role": "user"},
        {"id": 3, "name": "Charlie", "age": 19, "role": "user"},
        {"id": 4, "name": "Diana", "age": 42, "role": "moderator"}
        ])

def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello, world!"}

def test_get_users():
    response = client.get("/users")
    assert response.status_code == 200
    assert len(response.json()) == 4  # Assuming there are initially 4 users

def test_get_user():
    response = client.get("/users/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Alice"

def test_get_user_not_found():
    response = client.get("/users/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}

def test_create_user_invalid_age():
    response = client.post("/users",
                           json={
                               "name": "Frank",
                               "age": "not a number",
                               "role": "user"
                           })
    assert response.status_code == 422  # Unprocessable Content

def test_create_user():
    response = client.post(
        "/users",
        json={
            "name": "Ethan",
            "age": 28,
            "role": "user"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Ethan"
    assert response.json()["age"] == 28

def test_update_user():
    response = client.put(
        "/users/1",
        json={
            "name": "Alice Updated",
            "age": 26,
            "role": "admin"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Alice Updated"
    assert response.json()["age"] == 26

def test_patch_user():
    response = client.patch(
        "/users/1",
        json={
            "role": "moderator"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Alice"
    assert response.json()["role"] == "moderator"

def test_delete_user():
    response = client.delete("/users/1")

    assert response.status_code == 200