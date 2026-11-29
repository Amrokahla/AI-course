# Part A: the three warm-up snippets.

import math

s = {"a": 1, "c": 0, "b": 2}
order = sorted(s, key=s.get)
print(order[::-1])

hits = [0, 0, 1, 1, 2]
first = hits.index(1) + 1
print(1 / first)

for r in (1, 2, 3, 4):
    w = 1 / math.log2(r + 1)
    print(r, round(w, 2))
