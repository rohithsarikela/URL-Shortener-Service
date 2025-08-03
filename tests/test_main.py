import pytest
from app import create_app
import json

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    return app.test_client()

def test_shorten_and_redirect(client):
    response = client.post("/api/shorten", json={"url": "https://example.com"})
    assert response.status_code == 200
    data = json.loads(response.data)
    assert "short_code" in data

    short_code = data["short_code"]
    response = client.get(f"/{short_code}", follow_redirects=False)
    assert response.status_code == 302

def test_invalid_url(client):
    response = client.post("/api/shorten", json={"url": "badurl"})
    assert response.status_code == 400

def test_stats(client):
    response = client.post("/api/shorten", json={"url": "https://example.com"})
    data = json.loads(response.data)
    short_code = data["short_code"]

    client.get(f"/{short_code}")
    client.get(f"/{short_code}")

    stats = client.get(f"/api/stats/{short_code}")
    data = json.loads(stats.data)

    assert data["clicks"] == 2
    assert data["url"] == "https://example.com"

def test_redirect_invalid_code(client):
    response = client.get("/invalid123")
    assert response.status_code == 404

def test_stats_invalid_code(client):
    response = client.get("/api/stats/fake123")
    assert response.status_code == 404