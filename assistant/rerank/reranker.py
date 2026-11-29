# Reranker: rates a shortlist with the chat model in one call and re-orders it.

class Reranker:
    def __init__(self, gemini):
        self.gemini = gemini

    def rate(self, question, picked, template):
        block = "\n\n".join(f"[{n}] {c.text[:700]}"
                            for n, c in enumerate(picked, 1))
        reply = self.gemini.generate(template.format(q=question, p=block))

        marks = {}
        for line in reply.splitlines():
            if ":" not in line:
                continue
            left, right = line.split(":", 1)
            left, right = left.strip().strip("[]"), right.strip().split()
            if left.isdigit() and right and right[0].isdigit():
                marks[int(left)] = int(right[0])
        return marks

    def order(self, picked, marks):
        return sorted(range(len(picked)),
                      key=lambda i: (-marks.get(i + 1, -1), i))
