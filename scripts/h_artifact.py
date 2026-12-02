# Part H: what the caller controls when it launches the server, and what was built today.

import sys
from pathlib import Path

from mcp.client.stdio import StdioServerParameters

StdioServerParameters(command=sys.executable, args=["server/corpus_server.py"], cwd=".",
                      env={"PATH": "/usr/bin:/bin"})
print("the caller decides:", list(StdioServerParameters.model_fields))
print()

src = Path("server/corpus_server.py").read_text()
print("server file     :", len(src.splitlines()), "lines")
print("tools declared  :", src.count("@server.tool()"))
print("docstrings      :", src.count('"""') // 2)
print("handled errors  :", src.count("ToolError("))
print("README written  :", Path("server/README.md").exists())
