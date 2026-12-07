# The corpus tools as an MCP server: search by title, read one document by id.

from mcp.server.mcpserver import MCPServer

from assistant.data.dataset import Dataset


def corpus_server():
    docs = {d["id"]: d for d in Dataset().read("corpus.jsonl")}
    server = MCPServer(name="corpus-tools", version="0.1.0")

    @server.tool()
    def search_corpus(query: str, limit: int = 3) -> str:
        """Search the corpus by title and return matching ids."""
        hits = [d["id"] for d in docs.values() if query.lower() in d["title"].lower()]
        return ", ".join(hits[:limit]) or "no matches"

    @server.tool()
    def read_document(doc_id: str) -> str:
        """Read one document by id."""
        if doc_id not in docs:
            raise ValueError("no such document: " + doc_id)
        return docs[doc_id]["text"][:90]

    return server
