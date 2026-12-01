# The two corpus tools the agent can call: search returns ids and titles, read returns one document.

import numpy as np

from assistant.core.settings import settings
from assistant.data.dataset import Dataset


class CorpusTools:
    def __init__(self, gemini):
        self.gemini = gemini
        data = Dataset()
        self.chunks = data.read("chunks.jsonl")
        self.by_id = {d["id"]: d for d in data.read("corpus.jsonl")}
        store = np.load(f"{settings.data_dir}/chunk_index.npz", allow_pickle=False)
        self.index = store["vectors"]
        self.chunk_doc = list(store["doc_ids"])

    def search_corpus(self, query, k=3):
        q = np.asarray(self.gemini.embed_query(query), "float32")
        picked = np.argsort(self.index @ q)[::-1][:k]
        return {"results": [{"id": self.chunk_doc[j], "title": self.chunks[j]["title"]} for j in picked]}

    def read_document(self, doc_id):
        d = self.by_id.get(doc_id)
        return {"text": d["text"][:1200]} if d else {"error": "no such document"}

    def dispatch(self):
        return {"search_corpus": self.search_corpus, "read_document": self.read_document}
