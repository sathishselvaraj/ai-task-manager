from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "AI Task Manager"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "A FastAPI-based task management API with async SQLite support."
    DATABASE_URL: str = "sqlite+aiosqlite:///./tasks.db"
    DEBUG: bool = False

    class Config:
        env_file = ".env"


settings = Settings()
