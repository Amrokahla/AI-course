import numpy as np

from assistant.dataset import Dataset
from assistant.models import Chunk
from assistant.settings import settings
from assistant.store import ChunkStore

data = Dataset(settings)
store = ChunkStore(settings)

tags = {d["id"]: set(d["tags"]) for d in data.read("corpus.jsonl")}
index = np.load(f"{settings.data_dir}/chunk_index.npz")

chunks = []
for j, r in enumerate(data.read("chunks.jsonl")):
    chunks.append(Chunk(id=f"chunk-{j}", doc_id=r["doc_id"], title=r["title"],
                        part=r["part"], url=r["url"], text=r["text"],
                        tags=tags[r["doc_id"]]))

store.add(chunks, index["vectors"])
print(store.count(), "chunks stored in", settings.chroma_dir)
