# The recorded outputs of each prompt variant, and three cheap signals read straight off the text.

import json

from assistant.core.settings import settings


class Outputs:
    def __init__(self):
        with open(f"{settings.data_dir}/eval/outputs.json") as handle:
            self.rows = json.load(handle)
        self.kinds = sorted({o["kind"] for o in self.rows})

    def get(self, i, kind):
        return next(o for o in self.rows if o["i"] == i and o["kind"] == kind)

    @staticmethod
    def abstained(text):
        return "not in the source" in text.lower()

    def signals(self, kind):
        outs = [o for o in self.rows if o["kind"] == kind]
        toks = sorted(o["output_tokens"] for o in outs)
        return (toks[len(toks) // 2], sum(1 for o in outs if self.abstained(o["output"])),
                sum(1 for o in outs if "[" in o["output"]))
