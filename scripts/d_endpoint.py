# Part D: the agent in the reply shape, then real requests through a test client — 200, 422 and 429.

from fastapi.testclient import TestClient

from service.app import app, serve

print(serve("what is prolog?").model_dump())
print()

client = TestClient(app)
for label, q in (("normal", "what is prolog?"), ("empty", ""), ("expensive", "tell me everything about prolog")):
    print(f"{label:9}:", client.post("/ask", json={"question": q}).status_code)
print("health   :", client.get("/health").json())
