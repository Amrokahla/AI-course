# Part C: the request and reply as types, and the stand-in agent behind them.

from service.agent_stub import answer_question
from service.schema import Ask, Reply

print("the caller sends :", list(Ask.model_fields))
print("the caller trusts:", list(Reply.model_fields))
print("stand-in agent   :", answer_question("what is prolog?")["citations"])
