from assistant.client import Gemini
from assistant.dataset import Dataset
from assistant.prompts import JUDGE
from assistant.rerank import Reranker
from assistant.shortlist import Shortlist
from assistant.store import ChunkStore

gemini = Gemini()
shortlist = Shortlist(gemini, ChunkStore())
reranker = Reranker(gemini)

q = Dataset().questions()[0]
picked = shortlist.pick(q.title, q.own)
marks = reranker.rate(q.title, picked, JUDGE)

spread = {s: list(marks.values()).count(s) for s in (2, 1, 0)}
print("scored", len(marks), "of", len(picked), "->", spread)

order = reranker.order(picked, marks)
print("retrieval kept:", list(range(5)))
print("judge kept:    ", order[:5])
print("same five?", order[:5] == list(range(5)))
