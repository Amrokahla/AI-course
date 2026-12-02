# A client session connected to a server in the same process, over in-memory streams.

import asyncio
from contextlib import asynccontextmanager

from mcp.client.session import ClientSession
from mcp.shared.memory import create_client_server_memory_streams


@asynccontextmanager
async def connected(server):
    low = server._lowlevel_server
    opts = low.create_initialization_options()
    async with create_client_server_memory_streams() as (c, s):
        task = asyncio.create_task(low.run(s[0], s[1], opts, raise_exceptions=False))
        async with ClientSession(c[0], c[1]) as session:
            yield session
        task.cancel()
