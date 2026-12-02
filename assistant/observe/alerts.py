# Alerts: a per-run budget that blocks, against a rate that is reported — and what each one catches.


class BudgetAlert:
    def __init__(self, budget):
        self.budget = budget

    def over(self, population):
        return [n for n, s, _ in population.runs if population.cost(s) > self.budget]
