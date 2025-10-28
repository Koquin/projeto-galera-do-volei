from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

validToken = "token_for_iago3@gmail.com"
invalidToken = "invalid_token"
headers = {"Authorization": validToken}

#MATCHES TESTS ------------------------------------------------------------

def test_list_all_matches():
    response = client.get("/matches", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_get_match_by_id():
    response = client.get("/matches/1", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "organizador" in data


def test_get_match_by_invalid_id():
    response = client.get("/matches/999", headers=headers)
    assert response.status_code == 404


def test_get_matches_by_situacao():
    response = client.get("/matches?situacao=0", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert all(match["situacao"] == 0 for match in data)


def test_create_match():
    newMatch = {
            "categoria": 2,
            "preco": 30.0,
            "local": "Quadra C",
            "data": "2025-11-01",
            "situacao": 0,
            "jogadores": ["Iago", "Lucas"]
    }
    response = client.post("/matches", headers=headers, json=newMatch)
    assert response.status_code in (200, 201)
    assert "id" in response.json()
    assert response.json()["organizador"]["player"] == "Iago2"



def test_delete_match_not_organizer():
    response = client.delete("/matches/2", headers=headers)
    assert response.status_code == 403


def test_unauthorized_matches_access():
    response = client.get("/matches")
    assert response.status_code in (401, 422)

def test_update_match_situacao():
    payload = {"situacao": 2}
    response = client.put("/matches/1", headers=headers, json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["situacao"] == 2
    assert data["id"] == 1


def test_update_match_invalid_id():
    payload = {"situacao": 1}
    response = client.put("/matches/999", headers=headers, json=payload)
    assert response.status_code == 404


def test_update_match_missing_field():
    payload = {"errado": 10}
    response = client.put("/matches/1", headers=headers, json=payload)
    assert response.status_code in (400, 422)
    
def test_delete_match_as_organizer():
    response = client.delete(f"/matches/{1}", headers=headers)
    assert response.status_code in (200, 204)

