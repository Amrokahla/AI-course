# Part B: hand-wiring every agent to every tool, against one shared interface.

agents = ["research", "support", "ops"]
tools = ["search", "read", "email", "calendar"]

print("hand-written integrations:", len(agents) * len(tools))
print("with one interface       :", len(agents) + len(tools))
print("connections either way   :", len(agents) * len(tools))
