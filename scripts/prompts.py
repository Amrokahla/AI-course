# Prompt tokens per step for the six recorded runs, keyed by name.

from assistant.trace.runs import Runs

runs = Runs()
bad = runs.load("bad_run")
goal = runs.goal("bad_run")
PROMPTS = {"bad": [r["prompt"] for r in bad],
           "good": [r["prompt"] for r in runs.load("good_run")]}
for name, r in runs.load("limited_runs").items():
    PROMPTS[name] = [s["prompt"] for s in r["trace"] if "prompt" in s]
