# Part C: a step ceiling, then a budget checked after the call and before it.

from assistant.control.limits import Budget, StepCeiling
from scripts.runs import limited

ceiling = StepCeiling(3)
run = limited["ceiling"]
for r in run["trace"]:
    what = r.get("tool") or r["kind"]
    print(f"{r['step']}  {what:<15} {r['total']:>4} tok  running {r['spent']:>5}  "
          f"allowed {ceiling.allows(r['step'])}")
print("stopped by:", run["stopped"])
print()

budget = Budget(2000)
run = limited["budget"]                      # checked after each call
for r in run["trace"]:
    print(f"{r['step']}  {r.get('tool') or r['kind']:<15} running {r['spent']:>5}")
print("checked after: spent", run["spent"], "over by", budget.overshoot(run["spent"]))
print()

run = limited["capped"]                      # checked before each call
spent = 0
for r in run["trace"]:
    if r["kind"] == "refused":
        print(f"{r['step']}  REFUSED  {r['why']}")
        break
    print(f"{r['step']}  est {r['estimate']:>4}  actual {r['total']:>4}  running {r['spent']:>5}  "
          f"prompt low by {r['prompt'] - r['estimate']}")
    spent = r["spent"]
print("checked before: spent", run["spent"], "against", run["budget"])
