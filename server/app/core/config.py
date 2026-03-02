from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "ws-chat"
    API_PREFIX: str = "/api"

    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24

    DATABASE_URL: str  # postgresql+asyncpg://...
    REDIS_URL: str

    CORS_ORIGINS: List[str] = ["http://localhost:5173", "http://localhost"]

    class Config:
        env_file: ".env"


settings = Settings()