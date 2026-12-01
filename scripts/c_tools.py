# Part C: the two tools are plain functions, tested here without the model deciding anything.

from assistant.agent.tools import CorpusTools
from assistant.core.client import Gemini

tools = CorpusTools(Gemini())

for hit in tools.search_corpus("Prolog still used in AI")["results"]:
    print(hit["id"], hit["title"])

print(tools.read_document("ai-se-1531")["text"][:160])
print(tools.read_document("ai-se-0"))
