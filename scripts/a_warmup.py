# Part A: the three warm-up snippets.

spend = [10, 20, 30]
print(sum(spend) / 3)
print(sum(spend) / 1)

runs = [1, 1, 3, 9]
m = sum(runs) / 4
print(m, m in runs)

fails = 2
for n in (4, 40):
    print(n, 100 * fails / n)
