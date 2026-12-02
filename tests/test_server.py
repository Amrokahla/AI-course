# Launches server/corpus_server.py over stdio and checks each tool's result, including the expected error.

import asyncio
import sys

from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

CASES = [("search_corpus", {"query": "SEIF"}, False),
         ("read_document", {"doc_id": "ai-se-8048"}, False),
         ("read_document", {"doc_id": "nope"}, True)]


async def check():
    params = StdioServerParameters(command=sys.executable, args=["server/corpus_server.py"])
    failures = 0
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            for name, args, want in CASES:
                r = await session.call_tool(name, args)
                ok = r.is_error == want
                failures += not ok
                print("ok  " if ok else "FAIL", name, args, "is_error =", r.is_error)
    return failures


if __name__ == "__main__":
    sys.exit(asyncio.run(check()))
