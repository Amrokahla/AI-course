# RetrievalGrader: Corrective RAG's correct / ambiguous / incorrect decision.

class RetrievalGrader:
    def __init__(self, high=7, low=3):
        self.high = high
        self.low = low

    def grade(self, marks):
        best = max(marks.values(), default=0)
        if best >= self.high:
            return "correct"
        if best <= self.low:
            return "incorrect"
        return "ambiguous"
