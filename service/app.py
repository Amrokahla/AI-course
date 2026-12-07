# The FastAPI app: GET /health, and POST /ask wrapped in a post-condition and a per-request budget.

from fastapi import FastAPI, HTTPException

from service.agent_stub import answer_question
from service.schema import Ask, Reply

BUDGET = 2000

app = FastAPI(title="corpus-agent")


def serve(question):
    r = answer_question(question)
    cited = "[1]" in r["answer"]
    if cited and not r["citations"]:            # session 15 — a post-condition
        raise ValueError("cites a source it did not return")
    return Reply(answer=r["answer"], citations=r["citations"],
                 cost_tokens=r["steps"] * 300, grounded=cited)


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/ask", response_model=Reply)
def ask(body: Ask):
    reply = serve(body.question)
    if reply.cost_tokens > BUDGET:              # session 15 — a budget limit, at the front door
        raise HTTPException(429, "over the per-request budget")
    return reply
