# Settings read from .env: API key, model names and data paths.

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    google_api_key: str
    embed_model: str
    chat_model: str
    data_dir: str
    chroma_dir: str
    chroma_collection: str


settings = Settings()
