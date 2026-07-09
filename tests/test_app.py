import pytest
from app import app


def test_health_check():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_make_call_missing_numbers():
    client = app.test_client()
    response = client.post("/make_call", json={})
    assert response.status_code == 400
    assert "Missing source or destination phone number" in response.json["error"]
