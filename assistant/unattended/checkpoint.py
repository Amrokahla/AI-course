# A checkpoint file: one line per finished stage, with its result, so a restart can skip what is done.

import json
import os


class Checkpoint:
    def __init__(self, path):
        self.path = path
        os.makedirs(os.path.dirname(path), exist_ok=True)

    def clear(self):
        open(self.path, "w").close()

    def record(self, stage, result):
        with open(self.path, "a") as handle:
            handle.write(json.dumps({"stage": stage, "result": result}) + "\n")

    def done(self):
        with open(self.path) as handle:
            return {json.loads(line)["stage"]: json.loads(line)["result"] for line in handle}
