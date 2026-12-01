# Part G: the run that went wrong, and whether its source says what the answer claims.

from assistant.trace.runs import Runs

runs = Runs()
for r in runs.load("bad_run"):
    what = r.get("tool") or "answer"
    args = r.get("args") or {}
    detail = args.get("query") or args.get("doc_id") or ""
    print(f"{r['step']}  {what:<15} {str(detail)[:34]:<34}{r['prompt']:>5} in")

print()
source = runs.documents()["ai-se-8048"]["text"].lower()
for probe in ("four step", "sparse extended information", "inconsistent", "inconsistency"):
    print(f"{probe:32} in the source: {probe in source}")
