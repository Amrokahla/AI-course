# Sources: builds the numbered source block and parses citations (Session 10).

class Sources:
    def block(self, chunks):
        return "\n\n".join(f"[{n}] {c.title}\n{c.text}"
                           for n, c in enumerate(chunks, 1))

    def cited(self, answer):
        marks = []
        for piece in answer.split("[")[1:]:
            for part in piece.split("]")[0].split(","):
                if part.strip().isdigit():
                    marks.append(int(part.strip()))
        return sorted(set(marks))
