# Part D: one change read four ways — the total, per case, per criterion, and every score that moved.

from assistant.evalset.outputs import Outputs
from assistant.evalset.rubric import Rubric

rubric = Rubric()
print("whole set  :", rubric.total("plain"), "->", rubric.total("structured"))
print("cases worse:", len(rubric.worse()), "of", len(rubric.items))
print()

plain, structured = rubric.by_criterion("plain"), rubric.by_criterion("structured")
for name in rubric.criteria:
    back = "   moved backwards" if structured[name] < plain[name] else ""
    print(f"{name:26} {plain[name]:3} -> {structured[name]:3}{back}")
print()

moved = list(rubric.moved())
print("cells improved:", sum(1 for m in moved if m[3] > m[2]), " regressed:", sum(1 for m in moved if m[3] < m[2]))
for k, name, p, s in moved:
    if s < p:
        print(f"  item {k:>2} {name} {p} -> {s}")
print()

outputs = Outputs()
for kind in ("plain", "structured"):
    o = outputs.get(5, kind)
    print(f"item 5 {kind:11} {o['output_tokens']:3} tokens: {o['output'][:34]}")
print("scored:", rubric.items["5"]["plain"], "->", rubric.items["5"]["structured"])
