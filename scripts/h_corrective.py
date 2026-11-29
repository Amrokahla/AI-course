# Part H: route the twenty questions as Corrective RAG would.

from assistant.core.client import Gemini
from assistant.patterns.corrective import RetrievalGrader
from assistant.data.dataset import Dataset
from assistant.rerank.prompts import FINE
from assistant.rerank.reranker import Reranker
from assistant.retrieval.shortlist import Shortlist
from assistant.data.store import ChunkStore

gemini = Gemini()
shortlist = Shortlist(gemini, ChunkStore())
reranker = Reranker(gemini)
grader = RetrievalGrader(high=7, low=3)

routes = {"correct": 0, "ambiguous": 0, "incorrect": 0}
for q in Dataset().questions():
    picked = shortlist.pick(q.title, q.doc_id)
    routes[grader.grade(reranker.rate(q.title, picked, FINE))] += 1

print(routes)
