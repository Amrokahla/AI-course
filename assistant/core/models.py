# Data models: Chunk and Question.

from dataclasses import dataclass


@dataclass
class Chunk:
    id: str
    doc_id: str
    title: str
    part: int
    url: str
    text: str
    tags: set


@dataclass
class Question:
    id: int
    title: str
    doc_id: str
