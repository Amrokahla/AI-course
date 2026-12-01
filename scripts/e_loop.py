# Parts E and G: the whole loop on one goal, printed step by step.

from assistant.agent.loop import Agent
from assistant.agent.tools import CorpusTools
from assistant.core.client import Gemini
from scripts.goals import GOAL

gemini = Gemini()
agent = Agent(gemini, CorpusTools(gemini))
answer = agent.run(GOAL)

for r in agent.trace:
    if r["kind"] == "call":
        print(f"step {r['step']}: CALL {r['tool']}({r['args']})")
        for hit in r["result"].get("results", []):
            print("     ->", hit["title"][:60])
        if "text" in r["result"]:
            print("     ->", r["result"]["text"][:60].replace("\n", " "))
    else:
        print(f"step {r['step']}: ANSWER {r['text'][:300]}")
