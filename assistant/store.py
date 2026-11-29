import json

import numpy as np

from assistant.settings import settings


def read_jsonl(path):
    with open(path, encoding="utf-8") as handle:
        return [json.loads(line) for line in handle]


def write_jsonl(path, rows):
    with open(path, "w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def own_id(item):
    return "ai-se-" + str(item["id"])


docs = read_jsonl(settings.data_dir / "corpus.jsonl")
chunks = read_jsonl(settings.data_dir / "chunks.jsonl")
questions = read_jsonl(settings.data_dir / "eval_set.jsonl")
by_id = {d["id"]: d for d in docs}

store = np.load(settings.data_dir / "chunk_index.npz", allow_pickle=False)
chunk_index = store["vectors"]
chunk_doc = list(store["doc_ids"])
