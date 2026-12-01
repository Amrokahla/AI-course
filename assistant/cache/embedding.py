# Embedding cache: vectors keyed by model, task, dimensions and text, saved to a file so the next run starts warm.

import hashlib
import json
import os

from assistant.core.settings import settings


class EmbeddingCache:
    def __init__(self, gemini, path):
        self.gemini, self.path = gemini, path
        self.calls, self.store = 0, {}
        if os.path.exists(path):
            with open(path) as handle:
                self.store = json.load(handle)

    def key(self, text, task, dims):
        raw = f"{settings.embed_model}|{task}|{dims}|{text}"
        return hashlib.sha256(raw.encode()).hexdigest()

    def embed(self, texts, task="RETRIEVAL_DOCUMENT", dims=None):
        keys = [self.key(t, task, dims) for t in texts]
        todo = [t for t, k in zip(texts, keys) if k not in self.store]
        if todo:
            config = {"task_type": task}
            if dims:
                config["output_dimensionality"] = dims
            r = self.gemini.client.models.embed_content(
                model=settings.embed_model, contents=todo, config=config)
            self.calls += 1
            for t, e in zip(todo, r.embeddings):
                self.store[self.key(t, task, dims)] = e.values
        return [self.store[k] for k in keys]

    def save(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        with open(self.path, "w") as handle:
            json.dump(self.store, handle)
