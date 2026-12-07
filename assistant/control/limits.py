# The limits a loop checks between steps: a step ceiling, a token budget, a novelty check, a deadline and a stop flag.


class StepCeiling:
    def __init__(self, max_steps):
        self.max_steps = max_steps

    def allows(self, step):
        return step <= self.max_steps


class Budget:
    def __init__(self, limit, margin=0):
        self.limit, self.margin = limit, margin

    def allows(self, spent, estimate):
        """Checked before the call: what has been spent, plus what this call is expected to cost."""
        return spent + estimate + self.margin <= self.limit

    def overshoot(self, spent):
        return max(0, spent - self.limit)


class NoveltyCheck:
    def __init__(self):
        self.seen = set()

    def new(self, returned):
        """How many of the things this step returned the run had not already seen."""
        fresh = set(returned) - self.seen
        self.seen |= fresh
        return len(fresh)


class Deadline:
    def __init__(self, seconds, clock):
        self.seconds, self.clock = seconds, clock
        self.start = clock()

    def left(self):
        return self.seconds - (self.clock() - self.start)


class CancelFlag:
    def __init__(self):
        self.asked, self.by = False, None

    def ask(self, by):
        self.asked, self.by = True, by
