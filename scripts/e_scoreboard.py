# Part E: recall curve and the recall@5 / MRR / NDCG@5 scoreboard.

from assistant.core.client import Gemini
from assistant.data.dataset import Dataset
from assistant.evaluation.metrics import Metrics
from assistant.rerank.prompts import FINE, JUDGE
from assistant.evaluation.ranking import Ranking
from assistant.rerank.reranker import Reranker
from assistant.retrieval.shortlist import Shortlist
from assistant.data.store import ChunkStore

gemini = Gemini()
store = ChunkStore()
metrics = Metrics(store, Shortlist(gemini, store), Reranker(gemini),
                  Dataset().questions())
ranking = Ranking()

runs = metrics.graded_runs({"judge 0-2": JUDGE, "judge 0-10": FINE})
print(len(runs["retrieval"]), "questions with something relevant in the 20")
print()

for k in (1, 3, 5, 10, 20):
    scores = [ranking.recall_at(g, k) for g in runs["retrieval"]]
    print(f"recall@{k:<2} {ranking.mean(scores):.2f}")
print()

print(f"{'':11} recall@5   MRR  NDCG@5")
for name, rows in runs.items():
    recall = ranking.mean([ranking.recall_at(g, 5) for g in rows])
    mrr = ranking.mean([ranking.reciprocal_rank(g) for g in rows])
    ndcg = ranking.mean([ranking.ndcg_at(g, 5) for g in rows])
    print(f"{name:11} {recall:8.2f} {mrr:5.2f} {ndcg:7.2f}")
