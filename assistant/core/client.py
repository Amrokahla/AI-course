# Gemini wrapper: embeds queries and generates text.

from google import genai

from assistant.core.settings import CHAT, GOOGLE_API_KEY, MODEL, NO_THINK


class Gemini:
    def __init__(self):
        self.client = genai.Client(api_key=GOOGLE_API_KEY)

    def embed_query(self, text):
        r = self.client.models.embed_content(
            model=MODEL, contents=text,
            config={"task_type": "RETRIEVAL_QUERY"})
        return r.embeddings[0].values

    def generate(self, prompt):
        r = self.client.models.generate_content(
            model=CHAT, contents=prompt, config=NO_THINK)
        return r.text.strip()
