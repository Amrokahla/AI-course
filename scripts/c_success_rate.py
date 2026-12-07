# Part C: the success rate, and the same six runs counted with a different definition of success.

from assistant.observe.population import Population

population = Population()
print("completed   :", len(population.completed()), "of", len(population.runs))
print("success rate:", f"{100 * population.rate():.0f}%")
print()
total = population.total()
for label, count in (("a failure", 1), ("a success", 2)):
    print(f"half-answered counted as {label}: success rate {100 * count / len(population.runs):.0f}%, "
          f"cost per completed {total / count:g}")
