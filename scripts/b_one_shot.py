# Part B: everything so far answered one question in one call.

from assistant.core.client import Gemini

gemini = Gemini()
print(gemini.generate("Is Prolog still used in AI?")[:220])
