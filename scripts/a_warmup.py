# Part A: the three warm-up snippets.

work = ["a", "b", "c", "d"]
half = len(work) // 2
print(work[:half])
print(work[half:])

ctx = []
for s in "abc":
    ctx.append(s)
    print(len(ctx), sum(len(c) for c in ctx))

note = "found: x"
full = "found: x, 3 tries"
print(len(note))
print(len(full))
