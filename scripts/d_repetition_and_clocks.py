# Part D: the novelty check that stopped one run, then a deadline and a cancel flag read between steps.

from assistant.control.limits import CancelFlag, Deadline
from scripts.runs import limited

run = limited["repeat"]
for r in run["trace"]:
    verdict = "carry on" if r["new"] else "nothing new"
    print(f"{r['step']}  {r['tool']:<15}  new={r['new']}  {verdict}")
print("stopped by:", run["stopped"], "after", run["spent"], "tokens")
print()

for r in limited["budget"]["trace"]:          # different queries, nothing new from either
    if r["kind"] == "call":
        asked = r["args"].get("query") or r["args"]["doc_id"]
        print(f"{r['step']}  new={r['new']}  {asked[:40]}")
print()

clock = [0.0]
deadline = Deadline(3.0, lambda: clock[0])
for step in range(1, 7):
    if deadline.left() <= 0:
        print(f"{step}  no time left — refusing to start")
        break
    print(f"{step}  {deadline.left():.1f}s left, going ahead")
    clock[0] += 0.8                            # what one call costs, near enough
print(f"deadline 3.0s, actually took {clock[0]:.1f}s")
print()

stop = CancelFlag()
for step in range(1, 7):
    if stop.asked:
        print({"step": step, "kind": "cancelled", "by": stop.by})
        break
    print({"step": step, "kind": "call"})
    if step == 2:
        stop.ask("a person")                   # arrives mid-call
