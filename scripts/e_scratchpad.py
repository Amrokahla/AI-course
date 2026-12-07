# Part E: the run's notes written to a file outside the prompt, then read back.

from assistant.memory.scratchpad import Scratchpad
from assistant.trace.runs import Runs

pad = Scratchpad("data/memory/scratch.jsonl")
for r in Runs().load("bad_run"):
    if r.get("tool"):
        pad.note(r["step"], r["tool"], r["got"][:40])

notes = pad.read()
used = [n["tool"] for n in notes]
print("steps recorded :", len(notes))
print("read_document  :", used.count("read_document"))
print("search_corpus  :", used.count("search_corpus"))
print("first note     :", notes[0]["got"][:34])
