# What the model is told about each tool: name, description and argument schema.

from google.genai import types

TOOLS = types.Tool(function_declarations=[
    types.FunctionDeclaration(
        name="search_corpus",
        description=("Find documents about a topic. Returns ids "
                     "and titles only, not their text."),
        parameters={"type": "object",
                    "properties": {"query": {
                        "type": "string",
                        "description": "topic to find"}},
                    "required": ["query"]}),
    types.FunctionDeclaration(
        name="read_document",
        description=("Read the full text of one document, given "
                     "the id returned by search_corpus."),
        parameters={"type": "object",
                    "properties": {"doc_id": {
                        "type": "string",
                        "description": "id like ai-se-1234"}},
                    "required": ["doc_id"]}),
])
