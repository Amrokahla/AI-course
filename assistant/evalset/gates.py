# Regression gates: the aggregate, every case and every criterion, each allowed to block a change on its own.


class Gates:
    def __init__(self, rubric, before="plain", after="structured"):
        self.rubric, self.before, self.after = rubric, before, after

    def check(self):
        cells_worse = sum(1 for _, _, p, s in self.rubric.moved(self.before, self.after) if s < p)
        return [("aggregate must not drop", self.rubric.total(self.after) >= self.rubric.total(self.before)),
                ("no case total may drop", not self.rubric.worse(self.before, self.after)),
                ("no criterion may regress", cells_worse == 0)]
