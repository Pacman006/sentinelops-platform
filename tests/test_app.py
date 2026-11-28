from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "healthy"


def test_work():
    res = client.get("/work")
    assert res.status_code == 200
    assert "result" in res.json()


def test_metrics():
    res = client.get("/metrics")
    assert res.status_code == 200
    assert "sentinelops_requests_total" in res.text
