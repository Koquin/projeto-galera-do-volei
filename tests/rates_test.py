from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

validToken = "token_for_iago3@gmail.com"
invalidToken = "invalid_token"
headers = {"Authorization": validToken}

#Criar avaliação
def test_create_rate():
    payload = {
        "idRated": 2,
        "nota": 5,
        "avaliacao": "Excelente jogador!"
    }
    response = client.post("/rates", headers=headers, json=payload)
    assert response.status_code in (200, 201)
    data = response.json()
    assert "id" in data
    assert data["idRater"] == 2
    assert data["idRated"] == payload["idRated"]
    assert data["nota"] == payload["nota"]
    assert data["avaliacao"] == payload["avaliacao"]

def test_create_rate_conflict():
    #Tenta criar avaliação duplicada (mesmo rater e rated)
    payload = {
        "idRated": 2,
        "nota": 4,
        "avaliacao": "Outra avaliação"
    }
    response = client.post("/rates", headers=headers, json=payload)
    assert response.status_code == 409

#Listar avaliações
def test_list_rates():
    response = client.get("/rates", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert all("id" in r for r in data)
    assert all("idRater" in r for r in data)

def test_list_rates_filtered():
    response = client.get("/rates?idRated=2", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert all(r["idRated"] == 2 for r in data)

#Buscar avaliação por ID
def test_get_rate_by_id():
    response = client.get("/rates/1", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1

def test_get_rate_by_invalid_id():
    response = client.get("/rates/999", headers=headers)
    assert response.status_code == 404

#Deletar avaliação
def test_delete_rate():
    response = client.delete("/rates/1", headers=headers)
    assert response.status_code in (200, 204)

def test_delete_rate_not_found():
    response = client.delete("/rates/999", headers=headers)
    assert response.status_code == 404

#Acesso não autorizado
def test_unauthorized_rates_access():
    response = client.get("/rates")
    assert response.status_code in (401, 422)

def test_create_rate_invalid_token():
    payload = {
        "idRated": 2,
        "nota": 5,
        "avaliacao": "Avaliação teste"
    }
    response = client.post("/rates", headers={"Authorization": invalidToken}, json=payload)
    assert response.status_code in (401, 422)
