# Part F: HNSW recall@20 in Chroma at three search widths.

from assistant.core.client import Gemini
from assistant.data.dataset import Dataset
from assistant.indexes.bench import IndexBench
from assistant.data.vectors import Vectors

vectors = Vectors(Gemini())
bench = IndexBench(vectors.chunks(), vectors.queries(Dataset().questions()))

print("exact:", bench.recall(bench.exact))
for ef in (10, 50, 200):
    print(f"ef={ef:<4} recall@20 = {bench.recall(bench.hnsw(ef)):.2f}")
