# IndexBench: builds HNSW, IVF and IVF-PQ indexes and measures recall against exact search.

import chromadb
import faiss
import numpy as np


class IndexBench:
    def __init__(self, vectors, queries, k=20):
        self.vectors = vectors
        self.queries = queries
        self.k = k
        self.dim = vectors.shape[1]
        self.exact = [list(np.argsort(vectors @ q)[::-1][:k]) for q in queries]

    def recall(self, found):
        hits = sum(len(set(f) & set(e)) for f, e in zip(found, self.exact))
        return hits / (self.k * len(self.exact))

    def hnsw(self, ef):
        db = chromadb.EphemeralClient()
        col = db.get_or_create_collection(
            f"hnsw-ef-{ef}", metadata={"hnsw:space": "ip", "hnsw:search_ef": ef})
        ids = [str(j) for j in range(len(self.vectors))]
        for start in range(0, len(ids), 5000):
            col.add(ids=ids[start:start + 5000],
                    embeddings=self.vectors[start:start + 5000])
        rows = col.query(query_embeddings=self.queries, n_results=self.k)["ids"]
        return [[int(i) for i in row] for row in rows]

    def ivf(self, nlist=64):
        index = faiss.IndexIVFFlat(faiss.IndexFlatIP(self.dim), self.dim, nlist,
                                   faiss.METRIC_INNER_PRODUCT)
        index.train(self.vectors)
        index.add(self.vectors)
        return index

    def ivfpq(self, nlist=64, m=96):
        index = faiss.IndexIVFPQ(faiss.IndexFlatIP(self.dim), self.dim, nlist, m, 8,
                                 faiss.METRIC_INNER_PRODUCT)
        index.train(self.vectors)
        index.add(self.vectors)
        return index

    def search(self, index, nprobe, k=None):
        index.nprobe = nprobe
        _, found = index.search(self.queries, k or self.k)
        return found

    def rescore(self, found):
        return [sorted(row, key=lambda j: -float(self.vectors[j] @ q))[:self.k]
                for row, q in zip(found, self.queries)]
