# corpus-tools

An MCP server exposing two read-only tools over a local corpus.

## Run it

    pip install "mcp==2.2.0"
    python server/corpus_server.py

## What it can reach

Only `data/corpus.jsonl` in this repository. It opens no network connection and writes no files.

## Tools

- `search_corpus(query, limit=3)` — document ids whose title contains the query
- `read_document(doc_id)` — one document, first 80 characters; an unknown id is a tool error that says so

## Test it

    python -m tests.test_server
