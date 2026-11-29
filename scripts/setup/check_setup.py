# Checks the ChromaDB store and the evaluation questions are in place.

from assistant.core.settings import settings
from assistant.data.dataset import Dataset
from assistant.data.store import ChunkStore

store = ChunkStore()
questions = Dataset().questions()

print(store.count(), "chunks in", settings.chroma_collection)
print(len(questions), "questions")
