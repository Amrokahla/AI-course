# The context a run carries: how much of each prompt is re-read, and what a drop policy would have cost.


class ContextBudget:
    def __init__(self, steps):
        self.prompts = [r["prompt"] for r in steps if "prompt" in r]
        deltas = [b - a for a, b in zip(self.prompts, self.prompts[1:])]
        self.new = [self.prompts[0]] + deltas

    def reread_share(self):
        return sum(self.prompts[:-1]) / sum(self.prompts) * 100

    def cost(self, keep):
        """Prompt tokens over the run if step i only carried the steps keep(i) returns."""
        return sum(sum(self.new[j] for j in keep(i)) for i in range(len(self.new)))

    def keep_last(self, k):
        return lambda i: range(max(0, i - k + 1), i + 1)

    def keep_goal_and_last(self, k):
        return lambda i: sorted({0} | set(range(max(0, i - k + 1), i + 1)))

    def actual(self):
        return self.cost(lambda i: range(0, i + 1))
