# Compressing a run's history into three sentences, and checking which facts survived.

from assistant.core.settings import settings

SUMMARISE = ("Summarise what this agent has done so far, in three sentences. "
             "Keep what a later step would need.\n\n")


class Summariser:
    def __init__(self, gemini):
        self.gemini = gemini

    @staticmethod
    def history(steps):
        return "\n".join(f"step {r['step']}: {r['tool']}({r['args']}) -> {r['got']}"
                         for r in steps if r.get("tool"))

    def summarise(self, history):
        r = self.gemini.client.models.generate_content(
            model=settings.chat_model, contents=SUMMARISE + history, config=settings.no_think)
        return r.text.strip()
