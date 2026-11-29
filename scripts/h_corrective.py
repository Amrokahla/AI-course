from assistant.client import Gemini
from assistant.corrective import RetrievalGrader
from assistant.dataset import Dataset
from assistant.prompts import FINE
from assistant.rerank import Reranker
from assistant.shortlist import Shortlist
from assistant.store import ChunkStore

gemini = Gemini()
shortlist = Shortlist(gemini, ChunkStore())
reranker = Reranker(gemini)
grader = RetrievalGrader(high=7, low=3)

routes = {"correct": 0, "ambiguous": 0, "incorrect": 0}
for q in Dataset().questions():
    picked = shortlist.pick(q.title, q.own)
    routes[grader.grade(reranker.rate(q.title, picked, FINE))] += 1

print(routes)
