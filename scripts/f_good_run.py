# Part F: the run that went right, read forwards.

from assistant.trace.runs import Runs

for r in Runs().load("good_run"):
    what = r.get("tool") or "answer"
    print(f"{r['step']}  {what:<15} {r['prompt']:>4} in {r['reply']:>4} out")
