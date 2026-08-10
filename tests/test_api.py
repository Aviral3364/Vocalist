from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    """Test the basic health endpoint required by Cloud Run."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_list_drafts():
    """Test the drafts listing endpoint."""
    response = client.get("/drafts?user_id=test_user")
    assert response.status_code == 200
    data = response.json()
    assert "drafts" in data
    assert isinstance(data["drafts"], list)
