from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AGM Realty AI Assistant"
    app_env: str = "development"
    debug: bool = True
    database_url: str
    openai_api_key: str = ""
    openai_model: str = ""
    secret_key: str

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[1] / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
