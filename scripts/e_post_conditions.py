# Part E: nobody said done, and three post-conditions the failing answer passes anyway.

from assistant.trace.runs import Runs
from assistant.verify.checks import PostConditions
from scripts.runs import answer, bad

print("kinds:", [r["kind"] for r in bad])
print('the word "done" anywhere in the answer:', "done" in answer.lower())
print()

titles, found, lost = PostConditions.seen_ids(bad, Runs().documents())
print(len(titles), "distinct titles;", len(found), "resolved,", len(lost), "lost")
for t in lost:
    print("  lost:", len(t), "chars, ends", repr(t[-12:]))
print()

print("not empty           ", PostConditions.not_empty(answer))
print("cites something     ", PostConditions.cites_something(answer))
print("cites what it saw   ", PostConditions.cites_what_it_saw(answer, found))
