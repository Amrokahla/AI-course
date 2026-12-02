# Part G: a per-run budget against the six runs — what it stops, and what fails anyway.

from assistant.observe.alerts import BudgetAlert
from assistant.observe.population import Population

population = Population()
over = BudgetAlert(3000).over(population)
print("a 3000-token budget stops:", len(over), over)
print("runs that failed anyway  :", len(population.runs) - len(population.completed()))
