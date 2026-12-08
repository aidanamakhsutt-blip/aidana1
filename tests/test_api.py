from fastapi.testclient import TestClient

from app.main import app

GOOD = {"district": "Есиль", "rooms": 1, "area": 33.1, "floor": 2, "floors": 16, "year": 1994,
        "furniture": "yes", "dist_center": 3.3, "price": 165000, "photos": 1}


def test_health():
    with TestClient(app) as client:      # with — чтобы выполнился lifespan
        r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok", "model_loaded": True}


def test_predict_ok():
    with TestClient(app) as client:
        r = client.post("/predict", json=GOOD)
    assert r.status_code == 200
    assert 0 <= r.json()["rented_proba"] <= 1


def test_predict_invalid():
    with TestClient(app) as client:
        r = client.post("/predict", json={**GOOD, "price": -1})
    assert r.status_code == 422
