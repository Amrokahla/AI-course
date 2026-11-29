# Settings read from .env: API key, model names and data paths.

import os

from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.environ["GOOGLE_API_KEY"]
MODEL = os.environ["EMBED_MODEL"]
CHAT = os.environ["CHAT_MODEL"]
NO_THINK = {"thinking_config": {"thinking_budget": 0}}

DATA = os.environ["DATA_DIR"]
CHROMA_DIR = os.environ["CHROMA_DIR"]
CHROMA_COLLECTION = os.environ["CHROMA_COLLECTION"]
