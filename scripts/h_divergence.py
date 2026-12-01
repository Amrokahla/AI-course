# Part H: the step where the bad run stopped learning, and what carrying on cost.

from assistant.trace.reading import TraceReader
from assistant.trace.runs import Runs

bad = TraceReader(Runs().load("bad_run"))
for step, old, total in bad.repeats():
    print(f"step {step}: {old} of {total} titles already seen")

after, whole = bad.tokens_from(3)
print(f"tokens from step 3 onward: {after} of {whole} ({after / whole * 100:.0f}% of the run)")
