# Part G: the recorded runs replayed through a tool cache — one per run, then one shared.

from assistant.cache.tools import ToolCache
from assistant.trace.runs import Runs

runs = Runs()
traces = [runs.load("bad_run")] + [r["trace"] for r in runs.load("limited_runs").values()]


def replay(cache, run):
    for r in run:
        if r["kind"] == "call":
            cache.call(r["tool"], r["args"], lambda name, args, got=r.get("got"): got)


per_run = 0
for run in traces:
    cache = ToolCache()
    replay(cache, run)
    per_run += cache.hits

shared = ToolCache()
for run in traces:
    replay(shared, run)

print("a cache per run :", per_run, "hits")
print("one shared cache:", shared.hits, "hits,", shared.misses, "misses")
