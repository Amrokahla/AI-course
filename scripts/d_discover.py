# Part D: connect, initialize, and ask the server what it offers.

import asyncio

from assistant.servers.connect import connected
from assistant.servers.corpus import corpus_server


async def discover():
    async with connected(corpus_server()) as session:
        init = await session.initialize()
        print("server  :", init.server_info.name, init.server_info.version)
        print("protocol:", init.protocol_version)
        print()
        for t in (await session.list_tools()).tools:
            print(f"{t.name:15} {t.description}")

asyncio.run(discover())
