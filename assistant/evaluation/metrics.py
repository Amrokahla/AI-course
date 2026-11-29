# Metrics: top-5 hit count for a reranker, and graded runs for ranking metrics.

class Metrics:
    def __init__(self, store, shortlist, reranker, questions):
        self.store = store
        self.shortlist = shortlist
        self.reranker = reranker
        self.questions = questions

    def measure(self, template):
        kept = 0
        for q in self.questions:
            tags = self.store.tags(q.doc_id)
            picked = self.shortlist.pick(q.title, q.doc_id)
            marks = self.reranker.rate(q.title, picked, template)
            order = self.reranker.order(picked, marks)
            kept += sum(self.shortlist.relevant(picked[i], tags) for i in order[:5])
        return kept / len(self.questions)

    def grades(self, q, picked, order):
        tags = self.store.tags(q.doc_id)
        return [len(tags & picked[i].tags) for i in order]

    def graded_runs(self, templates):
        runs = {"retrieval": []}
        runs.update({name: [] for name in templates})
        for q in self.questions:
            picked = self.shortlist.pick(q.title, q.doc_id)
            if not any(self.grades(q, picked, range(len(picked)))):
                continue
            runs["retrieval"].append(self.grades(q, picked, range(len(picked))))
            for name, template in templates.items():
                marks = self.reranker.rate(q.title, picked, template)
                order = self.reranker.order(picked, marks)
                runs[name].append(self.grades(q, picked, order))
        return runs
