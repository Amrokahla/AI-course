# Part D: forcing a call with ANY, and blocking one with NONE.

from assistant.agent.loop import Agent
from assistant.agent.tools import CorpusTools
from assistant.core.client import Gemini
from scripts.goals import GOAL

gemini = Gemini()
agent = Agent(gemini, CorpusTools(gemini))

hello = agent.ask("Say hello.", mode="ANY")
part = hello.candidates[0].content.parts[0]
print("ANY  asked for:", part.function_call.name, dict(part.function_call.args))

blocked = agent.ask(GOAL, mode="NONE")
text = (blocked.text or "").strip()
reason = blocked.candidates[0].finish_reason
print("NONE answered :", text[:190] if text else f"no text, finish_reason={reason}")
