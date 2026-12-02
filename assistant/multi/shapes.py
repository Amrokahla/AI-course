# Three ways to arrange a task: one agent, an orchestrator with workers, or a handoff between two agents.


class Shapes:
    @staticmethod
    def single(task):
        return [("agent", s) for s in task]

    @staticmethod
    def orchestrated(task):
        return [("orchestrator", "plan")] + [("worker", s) for s in task] + [("orchestrator", "join")]

    @staticmethod
    def handoff(task):
        half = len(task) // 2
        return ([("first", s) for s in task[:half]] + [("first", "hand over")]
                + [("second", s) for s in task[half:]])

    def all(self):
        return [self.single, self.orchestrated, self.handoff]
