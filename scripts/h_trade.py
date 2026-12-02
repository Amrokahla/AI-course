# Part H: what each limit bought, against the one run that answered — wrongly.

from scripts.runs import bad, limited

whole = sum(r["total"] for r in bad)
rows = [("unlimited", len(bad), whole, "answered, wrongly")]
for name, run in limited.items():
    rows.append((name, len(run["trace"]), run["spent"], "stopped by " + run["stopped"]))

for name, steps, spent, how in rows:
    print(f"{name:9} {steps} steps {spent:>5} tokens  {spent / whole * 100:>3.0f}%  {how}")
