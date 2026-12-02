# Part F: spend that produced no completion, by why it stopped — and what a limit caught.

from assistant.observe.population import Population

population = Population()
wasted = population.wasted()
total_wasted = sum(c for _, c in wasted)
print(total_wasted, "tokens produced no completion, of", population.total())
for why, c in wasted:
    print(f"  {why:16} {c:5}  {100 * c / total_wasted:3.0f}%")
print()
stopped = [c for why, c in wasted if why != "half-answered"]
print("stopped by a limit:", sum(stopped), "over", len(stopped), " dearest:", max(stopped))
print("caught by nothing :", sum(c for why, c in wasted if why == "half-answered"))
