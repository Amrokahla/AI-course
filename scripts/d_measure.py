# Part D: top-5 hits after reranking, on the 0-2 and 0-10 scales.

from assistant.core.client import Gemini
from assistant.data.dataset import Dataset
from assistant.evaluation.metrics import Metrics
from assistant.rerank.prompts import FINE, JUDGE
from assistant.rerank.reranker import Reranker
from assistant.retrieval.shortlist import Shortlist
from assistant.data.store import ChunkStore

gemini = Gemini()
store = ChunkStore()
metrics = Metrics(store, Shortlist(gemini, store), Reranker(gemini),
                  Dataset().questions())

print("judged on the 0-2 scale: ", round(metrics.measure(JUDGE), 2), "of 5")
print("judged on the 0-10 scale:", round(metrics.measure(FINE), 2), "of 5")
