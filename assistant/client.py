from google import genai


class Gemini:
    def __init__(self, settings):
        self.client = genai.Client(api_key=settings.google_api_key)
        self.embed_model = settings.embed_model
        self.chat_model = settings.chat_model
        self.thinking_budget = settings.thinking_budget

    def embed_query(self, text):
        r = self.client.models.embed_content(
            model=self.embed_model, contents=text,
            config={"task_type": "RETRIEVAL_QUERY"})
        return r.embeddings[0].values

    def generate(self, prompt):
        r = self.client.models.generate_content(
            model=self.chat_model, contents=prompt,
            config={"thinking_config": {"thinking_budget": self.thinking_budget}})
        return r.text.strip()
