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
    no_think: dict = Field(default={"thinking_config": {"thinking_budget": 0}})


settings = Settings()
