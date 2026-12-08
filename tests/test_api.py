from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)        # «клиент», который шлёт запросы приложению без сервера

GOOD = {"district": "Есиль", "rooms": 1, "area": 33.1, "floor": 2, "floors": 16, "year": 1994,
        "furniture": "yes", "dist_center": 3.3, "price": 165000, "photos": 1}


def test_health():                                  # сервис жив
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_predict_ok():                              # корректный запрос даёт прогноз
    r = client.post("/predict", json=GOOD)
    assert r.status_code == 200
    assert 0 <= r.json()["rented_proba"] <= 1


def test_predict_invalid():                         # некорректный запрос отклонён
    r = client.post("/predict", json={**GOOD, "price": -1})
    assert r.status_code == 422
