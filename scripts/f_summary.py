# Part F: the run's history compressed to three sentences, and which facts the summary kept.

from assistant.core.client import Gemini
from assistant.memory.summary import Summariser
from assistant.trace.runs import Runs

history = Summariser.history(Runs().load("bad_run"))
print(len(history), "characters of history to compress")
summary = Summariser(Gemini()).summarise(history)
print(summary)
print()

for fact in ("ai-se-8048", "Kalman filter", "SE3 Transformer", "inconsistent", "algorithm doubt"):
    print(f"{fact:18} history={fact in history!s:5} summary={fact in summary}")
