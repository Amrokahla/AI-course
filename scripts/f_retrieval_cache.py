# Part F: twenty minutes of traffic through a retrieval cache with a 15-minute TTL, then an index rebuild.

import os
import time

from assistant.cache.embedding import EmbeddingCache
from assistant.cache.retrieval import RetrievalCache
from assistant.core.client import Gemini
from assistant.data.vectors import Vectors

PATH = "data/cache/queries.json"
if os.path.exists(PATH):
    os.remove(PATH)

gemini = Gemini()
queries = EmbeddingCache(gemini, PATH)
now = [0]
retrieval = RetrievalCache(queries, Vectors(gemini).chunks(), "s10-index-v1",
                           ttl=15 * 60, clock=lambda: now[0])

plan = [(0, "How do I prevent overfitting in a neural network?"),
        (1, "What does the learning rate control?"),
        (2, "how do I prevent overfitting in a neural network?"),
        (10, "What does the learning rate control?"),
        (20, "How do I prevent overfitting in a neural network?")]

for minute, q in plan:
    now[0] = minute * 60
    start = time.perf_counter()
    ids, how = retrieval.search(q)
    ms = (time.perf_counter() - start) * 1000
    print(f"min {minute:>2}  {how:4}  {ms:7.3f} ms  embed calls {queries.calls}")

retrieval.version = "s10-index-v2"
ids, how = retrieval.search("What does the learning rate control?")
print(how, "after the rebuild - embed calls still", queries.calls)
