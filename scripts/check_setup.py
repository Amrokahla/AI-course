from assistant.dataset import Dataset
from assistant.settings import settings
from assistant.store import ChunkStore

store = ChunkStore(settings)
questions = Dataset(settings).questions()

print(store.count(), "chunks in", settings.chroma_collection)
print(len(questions), "questions")
