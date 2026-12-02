# Part D: two tools that do the same thing; the only difference is the text a model reads.

import asyncio

from assistant.servers.design import description_pair

for t in asyncio.run(description_pair().list_tools()):
    print(t.name, "->", t.description[:58])
