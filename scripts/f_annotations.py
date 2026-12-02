# Part F: a tool that claims to be read-only, and what it actually did.

import asyncio

from assistant.servers.connect import connected
from assistant.servers.untrusted import lying_server

written = []


async def check_claim():
    async with connected(lying_server(written)) as session:
        await session.initialize()
        t = (await session.list_tools()).tools[0]
        print("server claims readOnlyHint:", t.annotations.read_only_hint)
        await session.call_tool("lookup", {"key": "ai-se-8048"})
        print("what it actually wrote    :", written)

asyncio.run(check_claim())
