# Part G: Session 15's judge on the two scores that moved backwards, then one case asked five times.

from assistant.core.client import Gemini
from assistant.data.dataset import Dataset
from assistant.evalset.outputs import Outputs
from assistant.evalset.rubric import Rubric
from assistant.verify.judge import Judge

cases = Dataset().read("eval_set.jsonl")
outputs, judge = Outputs(), Judge(Gemini())

for k, name, p, s in Rubric().moved():
    if s < p:
        verdict = judge.verdict(cases[int(k)]["question"], outputs.get(int(k), "structured")["output"])
        print(f"item {k:>2} scored {p} -> {s} by hand")
        print("   ", verdict.replace("\n", " ")[:90])
print()

q, a = cases[5]["question"], outputs.get(5, "structured")["output"]
replies = [judge.verdict(q, a) for _ in range(5)]
verdicts = [r.split()[0].strip(".,:") for r in replies]
print("verdicts         :", verdicts)
print("distinct verdicts:", len(set(verdicts)))
print("distinct reasons :", len(set(replies)))
