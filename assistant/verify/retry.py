# Self-correction: the failed check written as a complaint, sent back with the question, answer and source.

from assistant.core.settings import settings

COMPLAINT = """Your previous answer did not address part of the
question: {missing}.

QUESTION
{q}

YOUR PREVIOUS ANSWER
{a}

THE SOURCE YOU CITED
{s}

Answer again. If the source does not support an answer to that
part, say so plainly rather than leaving it out."""


class SelfCorrection:
    def __init__(self, gemini):
        self.gemini = gemini
        self.usage = None

    def retry(self, question, answer, source, missing):
        r = self.gemini.client.models.generate_content(
            model=settings.chat_model,
            contents=COMPLAINT.format(missing=missing, q=question, a=answer, s=source),
            config=settings.no_think)
        self.usage = r.usage_metadata
        return r.text.strip()
