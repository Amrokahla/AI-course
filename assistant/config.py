from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

MODEL = "gemini-embedding-001"
CHAT = "gemini-3.6-flash"
NO_THINK = {"thinking_config": {"thinking_budget": 0}}
