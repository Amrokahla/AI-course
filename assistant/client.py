from google import genai

from assistant.settings import settings

client = genai.Client(api_key=settings.google_api_key)
