# Reads a trace: per-step summary, prompt growth, the prompt/reply split, repeated results and wasted tokens.

import ast


class TraceReader:
    def __init__(self, steps):
        self.steps = steps

    def summary(self):
        for r in self.steps:
            what = r.get("tool") or r["kind"]
            print(f"{r['step']:>3}  {what:<16}{r['prompt']:>7} in {r['reply']:>5} out")

    def growth(self):
        prompts = [r["prompt"] for r in self.steps]
        return prompts, [b - a for a, b in zip(prompts, prompts[1:])]

    def split(self):
        prompt = sum(r["prompt"] for r in self.steps)
        reply = sum(r["reply"] for r in self.steps)
        return prompt, reply

    def repeats(self):
        seen = set()
        for r in self.steps:
            if r.get("tool") != "search_corpus":
                continue
            titles = set(ast.literal_eval(r["got"]))
            yield r["step"], len(titles & seen), len(titles)
            seen |= titles

    def tokens_from(self, step):
        after = sum(r["total"] for r in self.steps if r["step"] >= step)
        return after, sum(r["total"] for r in self.steps)
