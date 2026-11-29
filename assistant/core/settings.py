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

GOOGLE_API_KEY = settings.google_api_key
MODEL = settings.embed_model
CHAT = settings.chat_model
NO_THINK = {"thinking_config": {"thinking_budget": 0}}

DATA = settings.data_dir
CHROMA_DIR = settings.chroma_dir
CHROMA_COLLECTION = settings.chroma_collection
