# Part G: the failed check fed back as a complaint, and the same probes on the second attempt.

from assistant.core.client import Gemini
from assistant.trace.runs import Runs
from assistant.verify.retry import SelfCorrection
from scripts.runs import answer

runs = Runs()
question = runs.goal("bad_run").split(": ", 1)[1]
source = runs.documents()["ai-se-8048"]["text"].lower()

fixer = SelfCorrection(Gemini())
second = fixer.retry(question, answer, source, "why the algorithm produces inconsistent estimates")
print(second[:400])
print()
for probe in ("inconsistent", "inconsistency", "does not", "not support", "no information"):
    print(f"{probe:14} now present: {probe in second.lower()}")
print("retry cost:", fixer.usage.prompt_token_count, "prompt tokens,", fixer.usage.candidates_token_count, "back")
