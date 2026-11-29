from pathlib import Path

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ROOT / ".env")

    google_api_key: str
    embed_model: str
    chat_model: str
    thinking_budget: int
    data_dir: Path

    @field_validator("data_dir")
    @classmethod
    def from_root(cls, value):
        return value if value.is_absolute() else ROOT / value

    @property
    def no_think(self):
        return {"thinking_config": {"thinking_budget": self.thinking_budget}}


settings = Settings()
