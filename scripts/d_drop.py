# Part D: what dropping old steps would have saved, simulated over the recorded step sizes.

from assistant.memory.context import ContextBudget
from assistant.trace.runs import Runs

budget = ContextBudget(Runs().load("bad_run"))
actual = budget.actual()
for k in (1, 2, 3):
    c = budget.cost(budget.keep_last(k))
    print(f"keep last {k}:    {c:5}  {c / actual * 100:3.0f}%")
for k in (1, 2):
    c = budget.cost(budget.keep_goal_and_last(k))
    print(f"goal + last {k}:  {c:5}  {c / actual * 100:3.0f}%")

big = budget.new.index(max(budget.new[1:]))
print(f"biggest result: {budget.new[big]} tokens, step {big + 1}")
