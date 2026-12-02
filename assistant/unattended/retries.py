# A retry counter kept on disk, so a restarted process does not start counting from zero again.

import json
import os


class AttemptCounter:
    def __init__(self, path):
        self.path = path
        os.makedirs(os.path.dirname(path), exist_ok=True)

    def reset(self):
        with open(self.path, "w") as handle:
            json.dump(0, handle)

    def next(self):
        with open(self.path) as handle:
            n = json.load(handle) + 1
        with open(self.path, "w") as handle:
            json.dump(n, handle)
        return n
