# Part A: the three warm-up snippets.

scores = [[2, 2], [2, 0]]
print(sum(sum(v) for v in scores))

before = [2, 2, 0, 2]
after = [2, 0, 2, 2]
print(sum(before), sum(after))
print([b - a for a, b in zip(before, after)])

votes = ["yes", "yes", "no", "yes", "no"]
print("distinct:", len(set(votes)))
