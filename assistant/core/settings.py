# Settings read from .env: API key, model names and data paths.

import os

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    google_api_key: str = Field(default=os.environ["GOOGLE_API_KEY"])
    embed_model: str = Field(default=os.environ["EMBED_MODEL"])
    chat_model: str = Field(default=os.environ["CHAT_MODEL"])
    data_dir: str = Field(default=os.environ["DATA_DIR"])
    chroma_dir: str = Field(default=os.environ["CHROMA_DIR"])
    chroma_collection: str = Field(default=os.environ["CHROMA_COLLECTION"])


settings = Settings()

GOOGLE_API_KEY = settings.google_api_key
MODEL = settings.embed_model
CHAT = settings.chat_model
NO_THINK = {"thinking_config": {"thinking_budget": 0}}

DATA = settings.data_dir
CHROMA_DIR = settings.chroma_dir
CHROMA_COLLECTION = settings.chroma_collection
