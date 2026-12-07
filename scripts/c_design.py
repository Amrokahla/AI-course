# Part C: the same idea as a rough tool and a careful one — what a caller's model gets from each.

import asyncio

from assistant.data.dataset import Dataset
from assistant.servers.design import careful_server, rough_server

t = asyncio.run(rough_server().list_tools())[0]
print("rough   description:", repr(t.description))
for arg, spec in t.input_schema["properties"].items():
    print(f"  {arg:6} {spec}")
print()

docs = {d["id"]: d for d in Dataset().read("corpus.jsonl")}
t = asyncio.run(careful_server(docs).list_tools())[0]
print("careful description:", t.description)
print("required   :", t.input_schema["required"])
print("output     :", bool(t.output_schema))
