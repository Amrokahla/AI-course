# Part B: what each limit saved against the unlimited run.

from scripts.runs import bad, limited

whole = sum(r["total"] for r in bad)
print("unlimited:", len(bad), "steps,", whole, "tokens")
for name, run in limited.items():
    share = run["spent"] / whole * 100
    print(f"{name:9} {run['spent']:>5} tokens  {share:>3.0f}% of the unlimited run, stopped by {run['stopped']}")
