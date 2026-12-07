# Part C: Session 12's agent, now recording every step, run on a fresh goal and saved to data/runs.

from assistant.agent.loop import Agent
from assistant.agent.tools import CorpusTools
from assistant.core.client import Gemini
from assistant.trace.reading import TraceReader
from assistant.trace.runs import Runs
from scripts.goals import GOAL

gemini = Gemini()
agent = Agent(gemini, CorpusTools(gemini))
agent.run(GOAL)

TraceReader(agent.recorder.steps).summary()
Runs().save("my_run", GOAL, agent.recorder.steps)
print("saved to data/runs/my_run.json")
