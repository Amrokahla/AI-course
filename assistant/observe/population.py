# Every recorded run as one population: cost, success rate, cost per completion, spread and wasted spend.

from statistics import median

from assistant.trace.runs import Runs


class Population:
    def __init__(self):
        runs = Runs()
        self.limited = runs.load("limited_runs")
        self.runs = [("bad", runs.load("bad_run"), False), ("good", runs.load("good_run"), True)]
        self.runs += [(name, r["trace"], False) for name, r in self.limited.items()]

    @staticmethod
    def cost(steps):
        return sum(int(s["total"]) for s in steps if "total" in s)

    def total(self):
        return sum(self.cost(s) for _, s, _ in self.runs)

    def completed(self):
        return [n for n, _, ok in self.runs if ok]

    def rate(self):
        return len(self.completed()) / len(self.runs)

    def per_run(self):
        return self.total() / len(self.runs)

    def per_completed(self):
        return self.total() / len(self.completed())

    def spread(self):
        costs = sorted(self.cost(s) for _, s, _ in self.runs)
        return costs[0], median(costs), costs[-1], sum(costs) / len(costs)

    def wasted(self):
        why = {"bad": "half-answered", **{n: r["stopped"] for n, r in self.limited.items()}}
        failed = sorted(((self.cost(s), n) for n, s, ok in self.runs if not ok), reverse=True)
        return [(why[n], c) for c, n in failed]
