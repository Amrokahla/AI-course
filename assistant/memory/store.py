# State that outlives a run: facts written on purpose, with why and when, and an age check before trusting them.

import datetime
import json
import os


class MemoryStore:
    def __init__(self, path):
        self.path = path
        os.makedirs(os.path.dirname(path), exist_ok=True)

    def clear(self):
        open(self.path, "w").close()

    def remember(self, key, value, why, at):
        row = {"key": key, "value": value, "why": why, "at": at.isoformat()}
        with open(self.path, "a") as handle:
            handle.write(json.dumps(row) + "\n")

    def rows(self):
        with open(self.path) as handle:
            return [json.loads(line) for line in handle]

    def age(self, row, today):
        return (today - datetime.date.fromisoformat(row["at"])).days
