# Part B: what one agent already does — the failing run, counted.

from scripts.prompts import bad

tools = {r.get("tool") for r in bad if r.get("tool")}
print("one agent, one context :", len(bad), "steps")
print("tools it could reach   :", sorted(tools))
print("decisions it made alone:", len(bad))
