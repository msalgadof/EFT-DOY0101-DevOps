from app.main import app

def test_index_endpoint():
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert res.get_json()["status"] == "running"

def test_health_endpoint():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "healthy"
