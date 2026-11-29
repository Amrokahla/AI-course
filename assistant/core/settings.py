# Settings read from .env: API key, model names and data paths.

import os

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

load_dotenv()

GOOGLE_API_KEY = os.environ["GOOGLE_API_KEY"]
MODEL = os.environ["EMBED_MODEL"]
CHAT = os.environ["CHAT_MODEL"]
NO_THINK = {"thinking_config": {"thinking_budget": 0}}

DATA = os.environ["DATA_DIR"]
CHROMA_DIR = os.environ["CHROMA_DIR"]
CHROMA_COLLECTION = os.environ["CHROMA_COLLECTION"]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    google_api_key: str = Field(default=GOOGLE_API_KEY)
    embed_model: str = Field(default=MODEL)
    chat_model: str = Field(default=CHAT)
    data_dir: str = Field(default=DATA)
    chroma_dir: str = Field(default=CHROMA_DIR)
    chroma_collection: str = Field(default=CHROMA_COLLECTION)


settings = Settings()
