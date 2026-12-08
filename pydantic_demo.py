from pydantic import BaseModel, Field, ValidationError


class Flat(BaseModel):              # схема «квартира»
    district: str                   # строка, обязательное поле
    rooms: int = Field(ge=1)        # целое число не меньше 1
    price: float = Field(gt=0)      # число строго больше 0
    year: int | None = None         # необязательное: число или None


# 1. Строки "2" и "165000" Pydantic приведёт к числам
f = Flat(district="Есиль", rooms="2", price="165000")
print(f)                    # как выглядит объект
print(f.model_dump())       # объект → словарь

# 2. Некорректные данные: Pydantic соберёт все ошибки сразу
try:
    Flat(district="Есиль", rooms="две", price=-1)
except ValidationError as e:                  # перехватить ошибку проверки
    print("Ошибок:", e.error_count())
    for err in e.errors():                    # пройти по всем ошибкам
        print(err["loc"], err["msg"])         # в каком поле и что не так
