# Part C: criteria that never vary, a set with no wrong answers in it, and what the arguable verdicts share.

from collections import Counter

from assistant.evalset.rubric import Rubric
from assistant.trace.runs import Runs

for name, got, out_of, flat in Rubric().never_varies():
    print(f"{name:26} {got:3}/{out_of}", "NEVER VARIES" if flat else "varies")
print()

judged = Runs().load("judged")
print(Counter(d["verdict"] for d in judged))
print("a judge that always says yes:", sum(1 for d in judged if d["verdict"] == "correct"), "of", len(judged))
print("answers labelled incorrect  :", sum(1 for d in judged if d["verdict"] == "incorrect"))
debatable = [d for d in judged if d["verdict"] == "debatable"]
print("debatable verdicts:", len(debatable), " all of them refused:", all(d["abstained"] for d in debatable))
