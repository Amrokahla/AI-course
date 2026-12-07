# Part D: the prompt is most of every run's tokens.

from assistant.trace.reading import TraceReader
from assistant.trace.runs import Runs

runs = Runs()
for name in ("good_run", "bad_run"):
    reader = TraceReader(runs.load(name))
    prompt, reply = reader.split()
    print(f"{name:8} {len(reader.steps)} steps  prompt {prompt:5}  reply {reply:4}  "
          f"reply is {reply / (prompt + reply) * 100:.0f}% of it")
