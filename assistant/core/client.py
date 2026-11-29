# Gemini wrapper: embeds queries and generates text.

from google import genai

from assistant.core.settings import settings

NO_THINK = {"thinking_config": {"thinking_budget": 0}}


class Gemini:
    def __init__(self):
        self.client = genai.Client(api_key=settings.google_api_key)

    def embed_query(self, text):
        r = self.client.models.embed_content(
            model=settings.embed_model, contents=text,
            config={"task_type": "RETRIEVAL_QUERY"})
        return r.embeddings[0].values

    def generate(self, prompt):
        r = self.client.models.generate_content(
            model=settings.chat_model, contents=prompt, config=NO_THINK)
        return r.text.strip()
