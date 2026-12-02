# Part E: the spread across six runs, and how far the mean sits from any real run.

from assistant.observe.population import Population

population = Population()
cheapest, mid, dearest, mean = population.spread()
costs = [population.cost(s) for _, s, _ in population.runs]
print(f"cheapest {cheapest}  median {mid:.0f}  dearest {dearest}")
print("the one that completed:", next(population.cost(s) for _, s, ok in population.runs if ok))
print("mean of all six       :", round(mean))
print("nearest run to it     :", min(costs, key=lambda c: abs(c - mean)))
