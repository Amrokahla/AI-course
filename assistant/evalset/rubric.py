# Session 08's hand-scored rubric: totals, per case, per criterion, and every score that moved between variants.

import json

from assistant.core.settings import settings


class Rubric:
    def __init__(self):
        with open(f"{settings.data_dir}/eval/rubric.json") as handle:
            data = json.load(handle)
        self.criteria, self.scale, self.items = data["criteria"], data["scale"], data["items"]

    def total(self, variant):
        return sum(sum(self.items[k][variant]) for k in self.items)

    def score(self, k, variant):
        return sum(self.items[k][variant])

    def worse(self, before="plain", after="structured"):
        return [k for k in self.items if self.score(k, after) < self.score(k, before)]

    def by_criterion(self, variant):
        return {name: sum(self.items[k][variant][i] for k in self.items) for i, name in enumerate(self.criteria)}

    def never_varies(self):
        for i, name in enumerate(self.criteria):
            scores = [self.items[k][v][i] for k in self.items for v in ("plain", "structured")]
            yield name, sum(scores), 2 * len(scores), len(set(scores)) == 1

    def moved(self, before="plain", after="structured"):
        for k in sorted(self.items, key=int):
            for i, name in enumerate(self.criteria):
                p, s = self.items[k][before][i], self.items[k][after][i]
                if p != s:
                    yield k, name, p, s
