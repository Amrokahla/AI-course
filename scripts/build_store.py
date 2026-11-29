import numpy as np

from assistant.config import CHROMA_DIR, DATA
from assistant.dataset import Dataset
from assistant.models import Chunk
from assistant.store import ChunkStore

data = Dataset()
store = ChunkStore()

tags = {d["id"]: set(d["tags"]) for d in data.read("corpus.jsonl")}
index = np.load(f"{DATA}/chunk_index.npz")

chunks = []
for j, r in enumerate(data.read("chunks.jsonl")):
    chunks.append(Chunk(id=f"chunk-{j}", doc_id=r["doc_id"], title=r["title"],
                        part=r["part"], url=r["url"], text=r["text"],
                        tags=tags[r["doc_id"]]))

store.add(chunks, index["vectors"])
print(store.count(), "chunks stored in", CHROMA_DIR)
