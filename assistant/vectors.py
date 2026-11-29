import numpy as np

from assistant.config import DATA


class Vectors:
    def __init__(self, gemini):
        self.gemini = gemini

    def chunks(self):
        return np.load(f"{DATA}/chunk_index.npz")["vectors"]

    def queries(self, questions):
        return np.stack([np.asarray(self.gemini.embed_query(q.title), "float32")
                         for q in questions])
