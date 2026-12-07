# A scratchpad on disk: one line per step, outside the prompt, that the run can read back.

import json
import os


class Scratchpad:
    def __init__(self, path):
        self.path = path
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as handle:
            handle.write("")

    def note(self, step, tool, got):
        with open(self.path, "a") as handle:
            handle.write(json.dumps({"step": step, "tool": tool, "got": got}) + "\n")

    def read(self):
        with open(self.path) as handle:
            return [json.loads(line) for line in handle]
