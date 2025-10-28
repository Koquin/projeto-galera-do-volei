from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

validToken = "token_for_iago3@gmail.com"
invalidToken = "invalid_token"
headers = {"Authorization": validToken}

#STATUS DA API
def test_root_status():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API Online!"}
