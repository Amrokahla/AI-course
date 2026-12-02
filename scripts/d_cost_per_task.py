# Part D: the same spend divided by runs, then by completions — and the identity that links them.

from assistant.observe.population import Population

population = Population()
print("total spend       :", population.total(), "tokens")
print("cost per run      :", round(population.per_run()))
print("cost per completed:", round(population.per_completed()))
print("ratio             :", round(population.per_completed() / population.per_run(), 1))
print()
print("per run / success rate:", round(population.per_run() / population.rate()))
print("the same number       :", round(population.per_run() / population.rate()) == round(population.per_completed()))
