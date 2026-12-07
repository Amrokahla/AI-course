# Part G: the same failure called directly, then through the protocol, where it becomes a flag.

import asyncio
import logging

from assistant.servers.connect import connected
from assistant.servers.corpus import corpus_server

logging.disable(logging.CRITICAL)
server = corpus_server()


async def both_sides():
    try:
        await server.call_tool("read_document", {"doc_id": "x"})
    except Exception as e:
        print("direct call  ->", type(e).__name__)

    async with connected(server) as session:
        await session.initialize()
        r = await session.call_tool("read_document", {"doc_id": "x"})
        print("via a client -> is_error:", r.is_error)
        print("                content :", r.content[0].text)

asyncio.run(both_sides())
