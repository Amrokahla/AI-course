# Part A: the three warm-up snippets.

seen = {}
for q in "abaa":
    if q in seen:
        print(q, "from memory")
    else:
        seen[q] = q.upper()
print(seen)

a = (1.0, 0.0)
b = (0.8, 0.6)
dot = a[0]*b[0] + a[1]*b[1]
print(round(dot, 2), dot >= 0.95)

stored, ttl = 100, 30
for now in (110, 125, 140):
    if now - stored < ttl:
        print(now, "fresh")
    else:
        print(now, "expired")
