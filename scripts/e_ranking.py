# Part E: recall@k, reciprocal rank and NDCG on two toy rankings.

from assistant.evaluation.ranking import Ranking

ranking = Ranking()
a = [0, 0, 1, 1, 2]
b = [2, 1, 1, 0, 0]

print("recall@5 ", ranking.recall_at(a, 5), ranking.recall_at(b, 5))
print("recall@1 ", ranking.recall_at(a, 1), round(ranking.recall_at(b, 1), 2))
print("RR       ", round(ranking.reciprocal_rank(a), 2), ranking.reciprocal_rank(b))
print("NDCG@5   ", round(ranking.ndcg_at(a, 5), 2), round(ranking.ndcg_at(b, 5), 2))
