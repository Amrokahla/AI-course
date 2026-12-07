# Part F: Session 13's run split in half — what crosses the boundary and what the second agent never sees.

from scripts.prompts import bad, goal

first_half = bad[:3]
crossed = {"goal": goal,
           "found": [r["args"] for r in first_half if r.get("tool") == "read_document"]}

print("steps the first agent took :", len(first_half))
print("steps the second never saw :", len(first_half))
print("what crossed the boundary  :", crossed["found"])
