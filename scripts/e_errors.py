# Part E: one failure anticipated and explained, one not — as the caller sees each.

import asyncio
import logging

from assistant.servers.connect import connected
from assistant.servers.design import two_failures

logging.disable(logging.CRITICAL)


async def both():
    async with connected(two_failures()) as session:
        await session.initialize()
        for arg in ("nope", "ai-se-8048"):
            r = await session.call_tool("read_document", {"doc_id": arg})
            print(f"{arg:12} is_error={r.is_error}")
            print("   ", r.content[0].text)

asyncio.run(both())
