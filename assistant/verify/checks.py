# Post-conditions written before the answer exists, and a harness that runs them over every answer.

import ast
import re


class PostConditions:
    @staticmethod
    def not_empty(answer):
        return bool(answer.strip())

    @staticmethod
    def cites_something(answer):
        return bool(re.findall(r"ai-se-\d+|\[\d+\]", answer))

    @staticmethod
    def cites_what_it_saw(answer, seen):
        named = set(re.findall(r"ai-se-\d+", answer))
        return bool(named) and named <= seen

    @staticmethod
    def cites_in_range(answer, top=5):
        nums = [int(n) for g in re.findall(r"\[([\d,\s]+)\]", answer) for n in re.findall(r"\d+", g)]
        return all(1 <= i <= top for i in nums)

    @staticmethod
    def seen_ids(steps, documents):
        """Recover the document ids a run retrieved from the titles its trace kept."""
        by_title = {d["title"]: d["id"] for d in documents.values()}
        titles = set()
        for r in steps:
            if r.get("tool") == "search_corpus":
                titles |= set(ast.literal_eval(r["got"]))
        found = {by_title[t] for t in titles if t in by_title}
        lost = sorted(t for t in titles if t not in by_title)
        return titles, found, lost


class Harness:
    def __init__(self, checks):
        self.checks = checks

    def run(self, answers):
        for name, check in self.checks:
            ok = sum(1 for d in answers if check(d))
            yield name, ok, len(answers) - ok
