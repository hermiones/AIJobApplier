"""Basic API tests for AIJOBAPPLIER backend."""

from fastapi.testclient import TestClient

from app.core.config import settings
from app.main import app

settings.environment = "test"


def test_health_check():
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_root_endpoint():
    client = TestClient(app)
    response = client.get("/")
    assert response.status_code == 200
    payload = response.json()
    assert payload["name"] == "AIJOBAPPLIER"
    assert payload["version"] == "1.0.0"
