# Part B: what a step record holds, and where each step's tokens come from.

from assistant.trace.reading import TraceReader
from assistant.trace.runs import Runs

good = TraceReader(Runs().load("good_run"))
good.summary()

prompts, grew = good.growth()
print("prompt tokens per step:", prompts)
print("growth between steps:  ", grew)
