# Part F: the claim against its source, and the two halves of the question.

from assistant.trace.runs import Runs
from scripts.runs import answer

runs = Runs()
source = runs.documents()["ai-se-8048"]["text"].lower()
for probe in ("four step", "table 12.3", "page 310", "inconsistent", "inconsistency"):
    print(f"{probe:16} in the source: {probe in source}")
print()

print(runs.goal("bad_run"))
first = ("motion update", "four-step", "Table 12.3")
second = ("inconsistent", "inconsistency")
print("half one, what it is  :", all(w.lower() in answer.lower() for w in first))
print("half two, why it fails:", any(w.lower() in answer.lower() for w in second))
