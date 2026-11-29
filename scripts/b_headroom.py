# Part B: retrieval's top 5 against the best possible re-ordering of the top 20.

from assistant.core.client import Gemini
from assistant.data.dataset import Dataset
from assistant.retrieval.shortlist import Shortlist
from assistant.data.store import ChunkStore

store = ChunkStore()
shortlist = Shortlist(Gemini(), store)
questions = Dataset().questions()

base = ceiling = available = 0
for q in questions:
    tags = store.tags(q.doc_id)
    hits = [shortlist.relevant(c, tags) for c in shortlist.pick(q.title, q.doc_id)]

    base += sum(hits[:5])
    ceiling += min(5, sum(hits))
    available += sum(hits)

n = len(questions)
print("top 5 as retrieval ordered them:", round(base / n, 2), "of 5")
print("top 5 if perfectly re-ordered:  ", round(ceiling / n, 2), "of 5")
print("relevant chunks sitting in the 20:", round(available / n, 1))
