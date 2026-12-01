# Retrieval cache: chunk ids keyed by normalised query, k and index version, trusted only for a TTL.

import time

import numpy as np


class RetrievalCache:
    def __init__(self, embeddings, index, version, ttl, clock=time.time):
        self.embeddings, self.index = embeddings, index
        self.version, self.ttl, self.clock = version, ttl, clock
        self.store = {}

    def key(self, query, k):
        return (" ".join(query.lower().split()), k, self.version)

    def search(self, query, k=5):
        key = self.key(query, k)
        hit = self.store.get(key)
        if hit and self.clock() - hit["at"] < self.ttl:
            return hit["ids"], "hit"
        q = np.asarray(self.embeddings.embed([query], "RETRIEVAL_QUERY")[0], "float32")
        ids = [int(j) for j in np.argsort(self.index @ q)[::-1][:k]]
        self.store[key] = {"ids": ids, "at": self.clock()}
        return ids, "miss"
