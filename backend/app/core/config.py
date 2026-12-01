from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./orbitstack.db"
    CORS_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]
    PROJECT_NAME: str = "OrbitStack API"
    SEED_DEMO_DATA: bool = True

    class Config:
        env_file = ".env"

settings = Settings()
