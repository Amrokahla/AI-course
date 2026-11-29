# Part F: IVF-PQ memory and recall@20, before and after exact re-scoring.

from assistant.core.client import Gemini
from assistant.data.dataset import Dataset
from assistant.indexes.bench import IndexBench
from assistant.data.vectors import Vectors

vectors = Vectors(Gemini())
bench = IndexBench(vectors.chunks(), vectors.queries(Dataset().questions()))

pq = bench.ivfpq(nlist=64, m=96)
print("bytes per vector:", bench.dim * 4, "->", pq.code_size)
print(f"recall@20 = {bench.recall(bench.search(pq, 16)):.2f}")

wide = bench.search(pq, 16, k=100)
print(f"re-scored top 100: recall@20 = {bench.recall(bench.rescore(wide)):.2f}")
