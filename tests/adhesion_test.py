from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

validToken = "token_for_iago3@gmail.com"
invalidToken = "invalid_token"
headers = {"Authorization": validToken}

#ADHESION REQUESTS TESTS ------------------------------------------------------------

def test_create_join_request():
    """Deve permitir que um usuário envie um pedido de adesão para uma partida existente"""
    match_id = 1
    response = client.post(f"/matches/{match_id}/requests", headers=headers)
    assert response.status_code == 201, f"Status inesperado: {response.status_code}, body: {response.text}"
    data = response.json()
    assert data["message"] == "Pedido de adesão enviado com sucesso."


def test_create_join_request_unauthorized():
    """Deve retornar 401 se o usuário não estiver autenticado"""
    match_id = 1
    response = client.post(f"/matches/{match_id}/requests")
    assert response.status_code in (401, 422)


def test_create_join_request_invalid_match():
    """Deve retornar 404 se a partida não existir"""
    match_id = 999
    response = client.post(f"/matches/{match_id}/requests", headers=headers)
    assert response.status_code == 404


def test_create_join_request_conflict():
    """Deve retornar 409 se o usuário já tiver solicitado adesão para a mesma partida"""
    match_id = 1
    # Primeiro pedido deve passar
    client.post(f"/matches/{match_id}/requests", headers=headers)
    # Segundo deve dar conflito
    response = client.post(f"/matches/{match_id}/requests", headers=headers)
    assert response.status_code == 409
