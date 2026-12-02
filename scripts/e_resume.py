# Part E: can a stopped run be resumed from its trace? Then a checkpoint that makes it possible.

from assistant.trace.runs import Runs
from assistant.unattended.checkpoint import Checkpoint

stopped = Runs().load("limited_runs")["budget"]
tr = stopped["trace"]
print("stopped by  :", stopped["stopped"])
print("last stage  :", tr[-1]["step"], "of", len(tr))
print("spent       :", stopped["spent"], "tokens")
print("args kept   :", all("args" in s for s in tr if s.get("tool")))
print("results kept:", any("got" in s for s in tr))
print()

checkpoint = Checkpoint("data/unattended/checkpoint.jsonl")
checkpoint.clear()
for stage, result in (("search", "ai-se-8048"), ("read", "SEIF motion update...")):
    checkpoint.record(stage, result)
print("stages done:", sorted(checkpoint.done()))
