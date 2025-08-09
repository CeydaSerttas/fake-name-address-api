from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_generate_default():
    r = client.get("/v1/generate")
    assert r.status_code == 200
    j = r.json()
    assert j["count"] == 1
    assert len(j["data"]) == 1
    assert "name" in j["data"][0]
    assert "email" in j["data"][0]

def test_generate_seed_reproducible():
    r1 = client.get("/v1/generate", params={"seed": 42, "count": 2, "locale": "tr_TR"})
    r2 = client.get("/v1/generate", params={"seed": 42, "count": 2, "locale": "tr_TR"})
    assert r1.json()["data"] == r2.json()["data"]

def test_generate_field_filter():
    r = client.get("/v1/generate", params=[("fields","name"),("fields","email")])
    j = r.json()
    keys = set(j["data"][0].keys())
    assert keys == {"name", "email"}
