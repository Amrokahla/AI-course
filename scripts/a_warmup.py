# Part A: the three warm-up snippets.

log = []
for i in range(3):
    log.append({"s": i})
print(log[-1])

rows = [{"t": 10}, {"t": 25}]
print(sum(r["t"] for r in rows))

seen = set()
for x in "aba":
    print(x, x in seen)
    seen.add(x)
