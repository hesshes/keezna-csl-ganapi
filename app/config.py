from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    DEVICE: Literal["cpu", "cuda", "auto"] = "auto"
    MODEL_PATH: str = "models/cartoongan.ts"
    MAX_PIXELS: int = 6_000_000  # 6 million pixels
    OUTPUT_FORMAT: Literal["png", "jpeg", "jpg", "webp"] = "png"
    CORS_ALLOW_ORIGINS: str = "*"

settings = Settings()