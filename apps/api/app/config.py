from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration, read from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "Engineering Platform API"
    environment: str = "development"
    log_level: str = "INFO"
    database_url: str = "postgresql+psycopg://platform:platform@db:5432/platform"


settings = Settings()
