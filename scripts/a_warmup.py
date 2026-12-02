# Part A: the three warm-up snippets.

h = []
for s in "abc":
    h.append(s)
    print(len(h), "".join(h))

h = [1, 2, 3, 4, 5]
k = 2
print(h[-k:])
print(sum(h[-k:]))

with open("data/n.txt", "w") as f:
    f.write("seen: 3")
with open("data/n.txt") as f:
    print(f.read())
