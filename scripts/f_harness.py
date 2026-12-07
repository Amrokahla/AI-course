# Part F: three cheap checks over the twenty judged answers, and who the noisy one accused.

from assistant.verify.checks import Harness, PostConditions
from scripts.runs import judged

harness = Harness([("not empty", lambda d: PostConditions.not_empty(d["answer"])),
                   ("cites something", lambda d: "[" in d["answer"]),
                   ("cites in range", lambda d: PostConditions.cites_in_range(d["answer"]))])
for name, ok, failed in harness.run(judged):
    print(f"{name:16} {ok:2}/{len(judged)} pass  {failed:2} fail")
print()

flagged = [d for d in judged if "[" not in d["answer"]]
right = [d for d in flagged if d["verdict"] == "correct"]
print(len(flagged), "answers failed 'cites something';", len(right), "of them were judged correct by hand")
for d in right:
    print(" ", d["id"], d["title"][:40])
