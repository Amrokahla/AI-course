# Response cache: the exact request hashed into a key, the model's answer stored under it.

import hashlib
import json

from assistant.core.settings import settings


class ResponseCache:
    def __init__(self, gemini):
        self.gemini = gemini
        self.store = {}
        self.hits = self.misses = 0
        self.paid = self.saved = 0

    def key(self, prompt):
        raw = json.dumps([settings.chat_model, prompt, settings.no_think], sort_keys=True)
        return hashlib.sha256(raw.encode()).hexdigest()

    def ask(self, prompt):
        k = self.key(prompt)
        if k in self.store:
            self.hits += 1
            self.saved += self.store[k]["tokens"]
            return self.store[k]["text"]
        r = self.gemini.client.models.generate_content(
            model=settings.chat_model, contents=prompt, config=settings.no_think)
        tokens = r.usage_metadata.total_token_count
        self.store[k] = {"text": r.text.strip(), "tokens": tokens}
        self.misses += 1
        self.paid += tokens
        return self.store[k]["text"]
