from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

validToken = "token_for_iago3@gmail.com"
invalidToken = "invalid_token"
headers = {"Authorization": validToken}


#AUTH TESTS ---------------------------------------------------------------

def test_register_user():
    payload = {
        "username": "Iago",
        "email": "iago2@gmail.com",
        "password": "iago123",
        "age": 12,
        "gender": 1,
        "mainRole": 1,
        "secondaryRole": 2
    }
    response = client.post("/auth/register", json=payload)
    assert response.status_code in (200, 201)
    assert 'message' in response.json()


def test_register_existing_user():
    payload = {
            "username": "Iago2",
            "email": "iago3@gmail.com",
            "password": "hashed_iago123",
            "age": 90,
            "gender": 2,
            "mainRole": 3,
            "secondaryRole": 4,
    }
    response = client.post("/auth/register", json=payload)
    assert response.status_code == 409


def test_login_valid_user():
    payload = {
        "email": "iago3@gmail.com",
        "password": "iago123"
    }
    response = client.post("/auth/login", json=payload)
    assert response.status_code == 200
    assert "token" in response.json()


def test_login_invalid_password():
    payload = {
        "email": "iago3@gmail.com",
        "password": "senhaErrada"
    }
    response = client.post("/auth/login", json=payload)
    assert response.status_code in (401, 500)


#USER TESTS ---------------------------------------------------------------

def test_get_user_by_id():
    response = client.get("/users/2", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 2
    assert data["email"] == "iago3@gmail.com"


def test_update_user():
    payload = {
        "username": "IagoAtualizado",
        "email": "iago3@gmail.com",
        "password": "iago123",
        "age": 20,
        "mainRole": 2,
        "secondaryRole": 3
    }
    response = client.put("/users/", json=payload, headers=headers)
    assert response.status_code == 200
    assert response.json()["username"] == "IagoAtualizado"

def test_unauthorized_access():
    response = client.get("/users/2")
    assert response.status_code in (401, 422)

def test_delete_user():
    response = client.delete("/users/", headers=headers)
    assert response.status_code in (200, 204)

