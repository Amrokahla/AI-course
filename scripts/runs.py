# The recorded runs every script in this session reads: Session 13's failing run and the same goal under four limits.

from assistant.trace.runs import Runs

runs = Runs()
bad = runs.load("bad_run")
limited = runs.load("limited_runs")
judged = runs.load("judged")
answer = bad[-1]["text"]
