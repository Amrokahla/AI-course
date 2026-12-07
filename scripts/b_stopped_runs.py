# Part B: four runs that stopped early — what nobody was watching.

from assistant.trace.runs import Runs

limited = Runs().load("limited_runs")
print(len(limited), "runs that stopped early")
for name, r in limited.items():
    print(f"  {name:9} {len(r['trace'])} stages, stopped by {r['stopped']}")
