from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Crash Mind API"
    database_url: str = "sqlite:///./crashmind.db"
    cors_origins: list[str] = ["http://localhost:5173"]

    groq_api_key: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()