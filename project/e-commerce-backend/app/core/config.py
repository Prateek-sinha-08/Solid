from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache
from typing import ClassVar
from pathlib import Path

"""
---SRP---
Here we are acheiving the SRP which has one responsibility:
managing application configuration.

---DIP---
bcoz applcn can depend on settings abstr rather than reading the env var directly.

"""

BASE_DIR = Path(__file__).resolve().parents[2] # Go up two levels to reach the project root

class Settings(BaseSettings):
    #path of the .env file
    env_path: ClassVar[Path] = (
        # Path(__file__).resolve().parent.parent.parent/".env" #.env file is in the same directory as this config.py file
        BASE_DIR / ".env" #.env file is in the project root directory
    )
    model_config = SettingsConfigDict(  #model_config and env_path name are fixed and cannot be changed
        env_file=env_path, 
        env_file_encoding="utf-8",
        extra="ignore",
        # case_sensitive=True
    )
    APP_NAME: str = "SOLID E-commerce Backend"
    DEBUG: bool = True
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int = 5432
    DATABASE_POOL_SIZE: int = 5
    DATABASE_MAX_OVERFLOW: int = 10

    @property
    def DATABASE_URL(self) -> str:
        from sqlalchemy import URL

#postgresql+asyncpg://USER:PASSWORD@HOST:PORT/DATABASE
        return URL.create(
            drivername="postgresql+asyncpg",
            username=self.POSTGRES_USER,
            password=self.POSTGRES_PASSWORD,
            host=self.POSTGRES_HOST,
            port=self.POSTGRES_PORT,
            database=self.POSTGRES_DB
        ).render_as_string(hide_password=False)

@lru_cache()
def get_settings() -> Settings:
    return Settings()
