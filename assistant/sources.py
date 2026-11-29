from assistant.store import chunks


def source_block(picked):
    return "\n\n".join(f"[{n}] {chunks[j]['title']}\n{chunks[j]['text']}"
                       for n, j in enumerate(picked, 1))


def cited(answer):
    marks = []
    for piece in answer.split("[")[1:]:
        for part in piece.split("]")[0].split(","):
            if part.strip().isdigit():
                marks.append(int(part.strip()))
    return sorted(set(marks))
