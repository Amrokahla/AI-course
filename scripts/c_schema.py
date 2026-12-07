# Parts C and D: the schema the server derives from type hints — no client, no transport, no network.

import asyncio

from assistant.servers.corpus import corpus_server

tools = asyncio.run(corpus_server().list_tools())
first = tools[0]
print("name       :", first.name)
print("description:", first.description)
print("required   :", first.input_schema["required"])
print("properties :", list(first.input_schema["properties"]))
