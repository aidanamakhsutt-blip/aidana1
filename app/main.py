"""Веб-сервис: сдадут ли квартиру за 14 дней. Запуск: uv run uvicorn app.main:app"""
from fastapi import FastAPI

from app.predictor import RentalPredictor     # готовый класс из шага 2
from app.schemas import RentalRequest         # схема из шага 4

app = FastAPI(title="Аренда в Астане: сдадут ли за 14 дней")
predictor = RentalPredictor("models/model.joblib")   # модель загружается один раз


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")                         # на POST-запрос к /predict
def predict(req: RentalRequest):              # данные из тела запроса, проверенные схемой
    proba = predictor.predict(req.model_dump())   # схема → словарь → модель
    return {"rented_proba": round(proba, 3), "rented_14": proba >= 0.5}
