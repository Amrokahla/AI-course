# Part D: similarity of paraphrases and near-misses, then a semantic cache swept across thresholds.

import numpy as np

from assistant.cache.semantic import SemanticCache
from assistant.core.client import Gemini
from assistant.core.settings import settings
from scripts.pairs import GROUPS

texts = [t for g in GROUPS for t in g]
r = Gemini().client.models.embed_content(
    model=settings.embed_model, contents=texts, config={"task_type": "SEMANTIC_SIMILARITY"})
vecs = np.array([e.values for e in r.embeddings])
vecs /= np.linalg.norm(vecs, axis=1, keepdims=True)

for i, g in enumerate(GROUPS):
    base, same, near = vecs[3 * i: 3 * i + 3]
    print(f"{g[0][:34]:35} same intent {base @ same:.3f}   different {base @ near:.3f}")
print()


def replay(threshold):
    cache = SemanticCache(threshold)
    for i in range(len(GROUPS)):
        cache.add(vecs[3 * i], i)
    right = wrong = 0
    for i in range(len(GROUPS)):
        if cache.lookup(vecs[3 * i + 1]) is not None:
            right += 1
        if cache.lookup(vecs[3 * i + 2]) is not None:
            wrong += 1
    return right, wrong


for t in (0.85, 0.90, 0.95, 0.97, 0.98, 0.99):
    right, wrong = replay(t)
    print(f"{t:.2f}  saved {right + wrong}  right {right}  WRONG {wrong}")
