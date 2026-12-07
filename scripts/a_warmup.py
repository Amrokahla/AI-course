# Part A: the three warm-up snippets.

spent = 0
for cost in [40, 60, 80]:
    if spent + cost > 100:
        print("refused", cost)
        break
    spent += cost
print(spent)

seen = set()
for r in ["a", "b", "b"]:
    if r in seen:
        print("no progress")
    seen.add(r)

src = "Loebner Prize, 2015"
for w in ("2015", "capacity"):
    print(w, w in src)
