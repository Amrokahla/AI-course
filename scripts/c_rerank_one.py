# Part C: rerank one question's shortlist with the 0-2 judge.

from assistant.core.client import Gemini
from assistant.data.dataset import Dataset
from assistant.rerank.prompts import JUDGE
from assistant.rerank.reranker import Reranker
from assistant.retrieval.shortlist import Shortlist
from assistant.data.store import ChunkStore

gemini = Gemini()
shortlist = Shortlist(gemini, ChunkStore())
reranker = Reranker(gemini)

q = Dataset().questions()[0]
picked = shortlist.pick(q.title, q.doc_id)
marks = reranker.rate(q.title, picked, JUDGE)

spread = {s: list(marks.values()).count(s) for s in (2, 1, 0)}
print("scored", len(marks), "of", len(picked), "->", spread)

order = reranker.order(picked, marks)
print("retrieval kept:", list(range(5)))
print("judge kept:    ", order[:5])
print("same five?", order[:5] == list(range(5)))
