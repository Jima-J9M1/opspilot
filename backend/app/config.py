from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.5-flash"
    database_path: str = "./opspilot.db"
    mock_integrations: bool = True
    frontend_origin: str = "http://localhost:3000"
    google_credentials_path: str = "./google_credentials.json"
    google_token_path: str = "./google_token.json"
    google_calendar_id: str = "primary"
    gmail_draft_to: str = "me"

    model_config = SettingsConfigDict(env_file=(".env", ".env.local"), env_file_encoding="utf-8", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()
