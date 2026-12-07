# Loads the recorded runs in data/runs and saves new ones there.

import json

from assistant.core.settings import settings
from assistant.data.dataset import Dataset


class Runs:
    def path(self, name):
        return f"{settings.data_dir}/runs/{name}.json"

    def load(self, name):
        with open(self.path(name), encoding="utf-8") as handle:
            data = json.load(handle)
        if isinstance(data, dict) and "trace" in data:
            return data["trace"]
        return data

    def goal(self, name):
        with open(self.path(name), encoding="utf-8") as handle:
            return json.load(handle)["goal"]

    def save(self, name, goal, steps):
        with open(self.path(name), "w", encoding="utf-8") as handle:
            json.dump({"goal": goal, "trace": steps}, handle, indent=1, default=str)

    def documents(self):
        return {d["id"]: d for d in Dataset().read("corpus.jsonl")}
