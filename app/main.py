"""Веб-сервис: сдадут ли квартиру за 14 дней. Запуск: uv run uvicorn app.main:app"""
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import settings
from app.predictor import RentalPredictor
from app.schemas import RentalRequest

ml = {}   # здесь будет лежать загруженная модель


@asynccontextmanager
async def lifespan(app: FastAPI):
    ml["predictor"] = RentalPredictor(settings.model_path)    # при запуске сервера
    print(f"Модель загружена: {settings.model_path}")
    yield                                                    # сервер работает и отвечает
    ml.clear()                                               # при остановке сервера
    print("Сервис остановлен")


app = FastAPI(title="Аренда в Астане: сдадут ли за 14 дней", lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": "predictor" in ml}   # загружена ли модель


@app.post("/predict")
def predict(req: RentalRequest):
    proba = ml["predictor"].predict(req.model_dump())
    return {"rented_proba": round(proba, 3), "rented_14": proba >= 0.5}
