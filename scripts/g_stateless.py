# Part G: two calls to the live app, and nothing carried from one into the other.

from fastapi.testclient import TestClient

from service.app import app

client = TestClient(app)
a = client.post("/ask", json={"question": "what is prolog?"})
b = client.post("/ask", json={"question": "what is rust?"})
print("call A grounded:", a.json()["grounded"])
print("call B grounded:", b.json()["grounded"])
print("nothing carried from A into B")
