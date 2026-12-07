# Semantic cache: the nearest stored question above a similarity threshold returns its stored answer.

import numpy as np


class SemanticCache:
    def __init__(self, threshold):
        self.threshold = threshold
        self.vectors, self.answers = [], []

    def lookup(self, vector):
        if not self.vectors:
            return None
        sims = np.array(self.vectors) @ vector
        best = int(np.argmax(sims))
        if sims[best] >= self.threshold:
            return self.answers[best]
        return None

    def add(self, vector, answer):
        self.vectors.append(vector)
        self.answers.append(answer)
