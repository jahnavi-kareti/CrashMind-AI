from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_and_fetch_incident():
    response = client.post("/api/incidents/analyze", json={
        "description": "Multiple failed login attempts from an unknown IP",
        "category": "auto",
        "source": "test"
    })
    assert response.status_code == 201
    item = response.json()
    assert item["category"] == "cybersecurity"
    detail = client.get(f"/api/incidents/{item['id']}")
    assert detail.status_code == 200

def test_invalid_category_rejected():
    response = client.post("/api/incidents/analyze", json={
        "description": "A sufficiently long incident description",
        "category": "unknown"
    })
    assert response.status_code == 422
