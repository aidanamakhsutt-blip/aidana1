"""Настройки сервиса из переменных окружения и файла .env."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")   # читать .env, лишнее пропускать

    model_path: str = "models/model.joblib"      # значение по умолчанию, если в .env нет MODEL_PATH


settings = Settings()   # один объект настроек на весь проект
