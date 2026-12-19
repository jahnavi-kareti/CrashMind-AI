from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_agents_endpoint():
    response = client.get("/api/agents")
    assert response.status_code == 200
    names = [a["name"] for a in response.json()["agents"]]
    assert "Cybersecurity Agent" in names
    assert "IT/DevOps Agent" in names
