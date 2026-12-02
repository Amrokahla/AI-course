# Part F: the judge on the partial answer and two answers that were fine.

from assistant.core.client import Gemini
from assistant.trace.runs import Runs
from assistant.verify.judge import Judge
from scripts.runs import answer, judged

question = Runs().goal("bad_run").split(": ", 1)[1]
cases = [(question, answer),
         ("Is Prolog still used in AI?", next(d["answer"] for d in judged if d["id"] == 1531)),
         ("Into which subcategories can reinforcement learning be divided?",
          next(d["answer"] for d in judged if d["id"] == 22330))]

judge = Judge(Gemini())
for q, a in cases:
    print(q[:40])
    print("   ", judge.verdict(q, a).replace("\n", " ")[:120])
