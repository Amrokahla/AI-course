# Shortlist: the top 20 chunks for a question, and the tag-based relevance proxy.

class Shortlist:
    def __init__(self, gemini, store):
        self.gemini = gemini
        self.store = store

    def pick(self, question, doc_id=None, wide=20):
        return self.store.search(self.gemini.embed_query(question), wide, doc_id)

    def relevant(self, chunk, tags):
        return 1 if tags & chunk.tags else 0
