from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "Vesto Backend"
    API_V1_STR: str = "/api/v1"
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["*"]

    # Database
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "changeme"
    POSTGRES_DB: str = "vesto"
    DATABASE_URL: str | None = None

    # AI Models
    YOLO_MODEL_PATH: str = "yolo11n-cls.pt"  # Classification model

    class Config:
        env_file = ".env"

settings = Settings()
