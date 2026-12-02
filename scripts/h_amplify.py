# Part H: one wrong action on a six-hour clock, and each firing starting from what the last one wrote.

import json
import os

for days in (1, 7, 30):
    runs = days * 24 // 6
    print(f"{days:2}d: {runs:3} runs, {runs:3} wrong actions")
print()

path = "data/unattended/notes.jsonl"
os.makedirs(os.path.dirname(path), exist_ok=True)
open(path, "w").close()
for n in range(1, 5):
    with open(path) as handle:
        settled = sum(1 for _ in handle)
    with open(path, "a") as handle:
        handle.write(json.dumps({"firing": n}) + "\n")
    print(f"firing {n} started from {settled} settled")
