"""Контракт сервиса: какие данные принимает /predict."""
from typing import Literal

from pydantic import BaseModel, Field


class RentalRequest(BaseModel):
    """Десять признаков объявления — те же, на которых обучалась модель."""

    district: Literal["Алматы", "Байконур", "Есиль", "Нура", "Сарыарка"]  # район из списка
    rooms: int = Field(ge=1, le=6)                   # комнат от 1 до 6
    area: float = Field(gt=0)                        # площадь, м²
    floor: int = Field(ge=1)                         # этаж
    floors: int = Field(ge=1)                        # этажность дома
    year: int | None = None                          # год постройки — необязательно
    furniture: Literal["yes", "no"] | None = None    # мебель — необязательно
    dist_center: float = Field(ge=0)                 # расстояние до центра, км
    price: float = Field(gt=0)                       # цена, ₸ в месяц
    photos: int = Field(ge=0)                        # число фото
