# Part F: three cheap signals on every output, and the abstention rule against both regressions.

from assistant.evalset.outputs import Outputs
from assistant.evalset.rubric import Rubric

outputs = Outputs()
for kind in outputs.kinds:
    median, abstains, cites = outputs.signals(kind)
    print(f"{kind:11} median {median:5} tokens, abstains {abstains}, cites {cites}")
print()

for k, name, p, s in Rubric().moved():
    if s < p:
        text = outputs.get(int(k), "structured")["output"]
        print(f"item {k:>2}: {p} -> {s}, rule says", Outputs.abstained(text))
        print("        ", text[:46])
