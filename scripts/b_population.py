# Part B: every run this track has recorded, priced — and the seventh run that cannot be counted.

from assistant.observe.population import Population
from assistant.trace.runs import Runs

population = Population()
for name, steps, ok in population.runs:
    print(f"{name:9} {population.cost(steps):5} tokens  {'completed' if ok else 'failed'}")

early = Runs().load("early_run")
steps = early["trace"] if isinstance(early, dict) else early
print()
print("the Session 12 run finished:", steps[-1]["kind"] == "answer")
print("and carries token counts   :", any("total" in s for s in steps))
print("so the population is        ", len(population.runs), "runs")
