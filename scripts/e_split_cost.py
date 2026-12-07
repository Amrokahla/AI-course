# Part E: re-reading across six runs, the same run split in two, where splitting stops paying, and where to cut.

from assistant.multi.split import SplitCost
from scripts.prompts import PROMPTS

for name, p in sorted(PROMPTS.items(), key=lambda kv: len(kv[1])):
    split = SplitCost(p)
    print(f"{name:9} {len(p)} steps {sum(p):5} tok  {split.reread_share():4.0f}% re-read  "
          f"stops paying at a handoff of {split.crossover():>4} tokens")
print()

bad = SplitCost(PROMPTS["bad"])
print("single agent :", sum(bad.prompts))
print("split 3 + 3  :", bad.cost([3, 3], 99))
print("new content per step:", bad.new)
for parts in ([4, 2], [2, 4]):
    print(f"cut {parts[0]} + {parts[1]}: {bad.cost(parts, 250):5} tokens")
