from assistant.client import Gemini
from assistant.dataset import Dataset
from assistant.metrics import Metrics
from assistant.prompts import FINE, JUDGE
from assistant.rerank import Reranker
from assistant.shortlist import Shortlist
from assistant.store import ChunkStore

gemini = Gemini()
store = ChunkStore()
metrics = Metrics(store, Shortlist(gemini, store), Reranker(gemini),
                  Dataset().questions())

print("judged on the 0-2 scale: ", round(metrics.measure(JUDGE), 2), "of 5")
print("judged on the 0-10 scale:", round(metrics.measure(FINE), 2), "of 5")
