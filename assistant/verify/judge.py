# The judge: a second model call asked one narrow question — does this answer address the question?

from assistant.core.settings import settings

JUDGE = """Does the answer address the question that was asked?

Reply YES or NO, then one sentence of reason.

QUESTION
{q}

ANSWER
{a}"""


class Judge:
    def __init__(self, gemini):
        self.gemini = gemini

    def verdict(self, question, answer):
        r = self.gemini.client.models.generate_content(
            model=settings.chat_model, contents=JUDGE.format(q=question, a=answer), config=settings.no_think)
        return r.text.strip()
