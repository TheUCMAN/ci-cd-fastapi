from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

def test_hello():
    r = client.get("/hello/Vansh")
    assert r.status_code == 200
    assert "Vansh" in r.json()["message"]

def test_async_demo():
    r = client.get("/async-demo")
    assert r.status_code == 200
    assert r.json() == {"message": "This was async!"}
