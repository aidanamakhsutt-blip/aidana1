"""Веб-сервис: сдадут ли квартиру за 14 дней. Запуск: uv run uvicorn app.main:app"""
from fastapi import FastAPI

app = FastAPI(title="Аренда в Астане: сдадут ли за 14 дней")   # создаём приложение


@app.get("/health")           # на GET-запрос к /health отвечает функция ниже
def health():
    return {"status": "ok"}   # словарь FastAPI отдаст клиенту как JSON
