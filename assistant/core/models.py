# Data models: Chunk and Question.

from pydantic import BaseModel


class Chunk(BaseModel):
    id: str
    doc_id: str
    title: str
    part: int
    url: str
    text: str
    tags: set[str]


class Question(BaseModel):
    id: int
    title: str
    doc_id: str
