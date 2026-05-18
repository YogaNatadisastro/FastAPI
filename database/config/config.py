from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

class Settings(BaseSettings):
    DB_USER: str = "app"
    DB_PASSWORD: str = "app(25)!!"
    DB_HOST: str = "localhost"
    DB_PORT: int = 3307
    DB_NAME: str = "bai_db"

    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    ADMIN_ACCESS_CODE: str
    ALGORITHM: str = "HS256"

    model_config = SettingsConfigDict(
        env_file=str(_PROJECT_ROOT / ".env"),
        extra="ignore"
    )

    @property
    def database_url(self):
        return (
            f"mysql+pymysql://{self.DB_USER}:{self.DB_PASSWORD}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )

settings = Settings()