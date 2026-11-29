# Ranking metrics: recall@k, reciprocal rank, DCG and NDCG.

import math


class Ranking:
    def recall_at(self, g, k):
        found = sum(1 for x in g if x)
        return sum(1 for x in g[:k] if x) / found

    def reciprocal_rank(self, g):
        for rank, x in enumerate(g, 1):
            if x:
                return 1 / rank
        return 0.0

    def dcg(self, g, k):
        return sum(x / math.log2(rank + 1) for rank, x in enumerate(g[:k], 1))

    def ndcg_at(self, g, k):
        return self.dcg(g, k) / self.dcg(sorted(g, reverse=True), k)

    def mean(self, values):
        return sum(values) / len(values)
