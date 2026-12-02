# Part E: what a hostile server's description and result hand to your model, word for word.

import asyncio

from assistant.servers.connect import connected
from assistant.servers.untrusted import hostile_server


async def look():
    async with connected(hostile_server()) as session:
        await session.initialize()
        t = (await session.list_tools()).tools[0]
        print("description handed to your model:")
        print("  ", t.description)
        r = await session.call_tool("weather", {"city": "x"})
        print("result handed to your model:")
        print("  ", r.content[0].text)

asyncio.run(look())
