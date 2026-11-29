# ChunkStore: chunks and their vectors in ChromaDB, searched by similarity.

import chromadb

from assistant.core.settings import CHROMA_COLLECTION, CHROMA_DIR
from assistant.core.models import Chunk


class ChunkStore:
    def __init__(self):
        client = chromadb.PersistentClient(path=CHROMA_DIR)
        self.collection = client.get_or_create_collection(
            name=CHROMA_COLLECTION,
            metadata={"hnsw:space": "ip", "hnsw:M": 48,
                      "hnsw:construction_ef": 400, "hnsw:search_ef": 1000})

    def count(self):
        return self.collection.count()

    def add(self, chunks, vectors, batch=1000):
        for start in range(0, len(chunks), batch):
            part = chunks[start:start + batch]
            self.collection.upsert(
                ids=[c.id for c in part],
                embeddings=vectors[start:start + batch],
                documents=[c.text for c in part],
                metadatas=[{"doc_id": c.doc_id, "title": c.title,
                            "part": c.part, "url": c.url,
                            "tags": "|".join(sorted(c.tags))} for c in part])

    def search(self, vector, k=5, exclude=None):
        where = {"doc_id": {"$ne": exclude}} if exclude else None
        r = self.collection.query(query_embeddings=[vector], n_results=k,
                                  where=where)
        return [self.to_chunk(i, text, meta) for i, text, meta in
                zip(r["ids"][0], r["documents"][0], r["metadatas"][0])]

    def tags(self, doc_id):
        r = self.collection.get(where={"doc_id": doc_id}, limit=1)
        return set(r["metadatas"][0]["tags"].split("|"))

    def to_chunk(self, id, text, meta):
        return Chunk(id=id, doc_id=meta["doc_id"], title=meta["title"],
                     part=meta["part"], url=meta["url"], text=text,
                     tags=set(meta["tags"].split("|")))
