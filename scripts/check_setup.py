from assistant.config import CHROMA_COLLECTION
from assistant.dataset import Dataset
from assistant.store import ChunkStore

store = ChunkStore()
questions = Dataset().questions()

print(store.count(), "chunks in", CHROMA_COLLECTION)
print(len(questions), "questions")
