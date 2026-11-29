# Part F: IVF recall@20 as more cells are probed.

from assistant.core.client import Gemini
from assistant.data.dataset import Dataset
from assistant.indexes.bench import IndexBench
from assistant.data.vectors import Vectors

vectors = Vectors(Gemini())
bench = IndexBench(vectors.chunks(), vectors.queries(Dataset().questions()))

ivf = bench.ivf(nlist=64)
for nprobe in (1, 4, 16, 64):
    print(f"nprobe={nprobe:<3} recall@20 = {bench.recall(bench.search(ivf, nprobe)):.2f}")
