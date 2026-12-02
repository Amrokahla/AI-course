# A declared stand-in for the agent, so the service runs deterministically without a key; swap in assistant.agent.

CORPUS = {"prolog": ("Prolog is a logic programming language used in AI for rule-based reasoning.", "ai-se-1531")}


def answer_question(question):
    key = next((k for k in CORPUS if k in question.lower()), None)
    if key is None:
        return {"answer": "not in the corpus", "citations": [], "steps": 1}
    text, doc = CORPUS[key]
    steps = 9 if "everything" in question else 3
    return {"answer": f"{text} [1]", "citations": [doc], "steps": steps}
