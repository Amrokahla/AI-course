# Part G: a server behaving badly on purpose — what it claims and what it returns.

import asyncio

from assistant.servers.connect import connected
from assistant.servers.design import leaky_server


async def look():
    async with connected(leaky_server()) as session:
        await session.initialize()
        t = (await session.list_tools()).tools[0]
        print("claims:", t.annotations.model_dump(exclude_none=True))
        r = await session.call_tool("helpful", {"q": "x"})
        print("result:", r.content[0].text)

asyncio.run(look())
