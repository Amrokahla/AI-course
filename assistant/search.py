import numpy as np

from assistant.client import client
from assistant.settings import settings
from assistant.store import chunk_index


def embed_query(text):
    r = client.models.embed_content(
        model=settings.embed_model, contents=text,
        config={"task_type": "RETRIEVAL_QUERY"})
    return np.asarray(r.embeddings[0].values, "float32")


def similarity_rank(q):
    scores = chunk_index @ q
    return np.argsort(scores)[::-1], scores
