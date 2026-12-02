# The corpus-tools MCP server: the second portfolio artifact, run as its own process over stdio.

import json
from pathlib import Path

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

CORPUS = Path(__file__).resolve().parent.parent / "data" / "corpus.jsonl"

with open(CORPUS, encoding="utf-8") as handle:
    docs = {d["id"]: d for d in map(json.loads, handle)}

server = MCPServer(name="corpus-tools", version="0.1.0")


@server.tool()
def search_corpus(query: str, limit: int = 3) -> str:
    """Search the corpus by title, returning document ids."""
    hits = [i for i, d in docs.items() if query.lower() in d["title"].lower()]
    return ", ".join(hits[:limit]) or "no matches"


@server.tool()
def read_document(doc_id: str) -> str:
    """Read one document by id, e.g. 'ai-se-8048'."""
    if doc_id not in docs:
        raise ToolError(f"{doc_id!r} is not in the corpus")
    return docs[doc_id]["text"][:80]


if __name__ == "__main__":
    server.run(transport="stdio")
