# Part A: the three warm-up snippets.

seen = set()
for job in ("a", "b", "a"):
    if job in seen:
        print("skip", job)
    seen.add(job)

done = ["search", "read"]
todo = ["search", "read", "check"]
print([s for s in todo if s not in done])

queue = []
for job in ("read", "send"):
    if job == "send":
        queue.append(job)
print("waiting:", queue)
