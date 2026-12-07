# Part E: thirty chunks embedded once, edited, reloaded from disk, and asked for at new dimensions.

import math
import os

from assistant.cache.embedding import EmbeddingCache
from assistant.core.client import Gemini
from assistant.data.dataset import Dataset

PATH = "data/cache/embeddings.json"
if os.path.exists(PATH):
    os.remove(PATH)

gemini = Gemini()
data = Dataset()
chunks = data.read("chunks.jsonl")
texts = [c["text"] for c in chunks[:30]]

cache = EmbeddingCache(gemini, PATH)
cache.embed(texts)
print("first index   :", cache.calls, "call,", len(texts), "chunks")

edited = texts[:27] + [t + " (updated)" for t in texts[27:]]
cache.embed(edited)
print("3 chunks edit :", cache.calls, "calls in total")
cache.save()

again = EmbeddingCache(gemini, PATH)
again.embed(edited)
print("next morning  :", again.calls, "calls")

again.embed(texts[:3], dims=768)
print("new dimensions:", again.calls, "call - dims are in the key")
print()

changed = {d["id"] for d in data.read("corpus.jsonl")[:50]}
redo = [c for c in chunks if c["doc_id"] in changed]
print("full re-index:", math.ceil(len(chunks) / 100), "calls,", len(chunks), "chunks")
print("cached       :", math.ceil(len(redo) / 100), "call, ", len(redo), "chunks")
