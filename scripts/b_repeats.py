# Part B: what five runs of one goal repeat — tool calls and prompt tokens.

import json

from assistant.trace.runs import Runs

runs = Runs()
traces = [runs.load("bad_run")] + [r["trace"] for r in runs.load("limited_runs").values()]
calls = [r for run in traces for r in run if r["kind"] == "call"]
asked = [(r["tool"], json.dumps(r["args"], sort_keys=True)) for r in calls]
sent = sum(r["prompt"] for run in traces for r in run if r.get("prompt"))

print(len(traces), "runs of the same goal")
print(len(calls), "tool calls,", len(set(asked)), "distinct")
print(sent, "prompt tokens sent in total")
