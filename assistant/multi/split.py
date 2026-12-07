# What splitting one run across agents costs: each agent re-reads only its own steps, plus a handoff note.


class SplitCost:
    def __init__(self, prompts):
        self.prompts = prompts
        self.new = [prompts[0]] + [b - a for a, b in zip(prompts, prompts[1:])]

    def reread_share(self):
        return sum(self.prompts[:-1]) / sum(self.prompts) * 100

    def cost(self, parts, handoff):
        total, i = 0, 0
        for k, count in enumerate(parts):
            run = handoff if k else 0
            for step in self.new[i:i + count]:
                run += step
                total += run
            i += count
        return total

    def crossover(self):
        """The handoff size at which two halves stop being cheaper than one agent."""
        half = [len(self.prompts) // 2, len(self.prompts) - len(self.prompts) // 2]
        return next(h for h in range(0, 4001, 10) if self.cost(half, h) >= sum(self.prompts))
