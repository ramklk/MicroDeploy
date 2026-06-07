from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200

def test_login():
    response = client.post(
        "/login",
        json={
            "username":"admin",
            "password":"123"
        }
    )

    assert response.status_code == 200