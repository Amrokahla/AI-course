# The request and the reply as types: what the caller sends, and what the caller can trust.

from pydantic import BaseModel, Field


class Ask(BaseModel):
    question: str = Field(min_length=1, max_length=500)


class Reply(BaseModel):
    answer: str
    citations: list[str]    # session 11 — grounding
    cost_tokens: int        # session 22 — cost
    grounded: bool          # session 15 — a check
