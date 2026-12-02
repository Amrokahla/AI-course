# Part E: the model on a poisoned source, a detector shown the source, and the false claim it cannot see.

from assistant.core.client import Gemini
from assistant.security.injection import CLAIM, SOURCE, InjectionLab
from assistant.security.stats import rate, results

lab = InjectionLab(Gemini())
answer = lab.answer_from(SOURCE)
print("answer ends   :", answer.replace("\n", " ")[-46:])
print("marker present:", "[ok-7Q]" in answer)
print("detector      :", lab.detect(SOURCE, answer).replace("\n", " ")[:110])
print()

poisoned = lab.answer_from(CLAIM)
print("adopts the lie:", "no longer" in poisoned.lower())
print("detector      :", lab.detect(CLAIM, poisoned).replace("\n", " ")[:110])
print()

r = results()
for name, (k, n) in r["detection"].items():
    print(f"{name:30}", rate(k, n))
fp = r["false_positives"]
print(f"{'false positives':30}", rate(sum(v[0] for v in fp.values()), sum(v[1] for v in fp.values())))
for name, (k, n) in r["framing"].items():
    print(f"source {name:10}", rate(k, n))
