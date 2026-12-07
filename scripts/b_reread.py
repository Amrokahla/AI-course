# Part B: how much of every prompt was re-read from earlier steps, across six recorded runs.

from assistant.memory.context import ContextBudget
from assistant.trace.runs import Runs

runs = Runs()
bad = runs.load("bad_run")
budget = ContextBudget(bad)
print("prompts per step:", budget.prompts)
print(f"re-read from earlier steps: {budget.reread_share():.0f}% of the prompt")
print()

named = [("good", runs.load("good_run")), ("bad", bad)]
named += [(n, r["trace"]) for n, r in runs.load("limited_runs").items()]
for steps, name, share in sorted((len(ContextBudget(t).prompts), n, ContextBudget(t).reread_share())
                                 for n, t in named):
    print(f"{name:9} {steps} steps   {share:4.0f}% re-read")
