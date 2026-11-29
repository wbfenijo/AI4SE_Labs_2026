# Task 7 — local MCP server

The single-tool stdio server is `echo_mcp.py`; the project-local `opencode.json` connects it as `week08_demo`. It uses only Python's standard library.

Verification: `opencode mcp list` reported `week08_demo connected`, `python3 -m py_compile Week_08_Dissecting/Assignments/Task_7/echo_mcp.py` passed, and the assistant called `week08_demo.echo_text` with `Week 08 local MCP tool works`; the tool returned `Week 08 local MCP tool works`.
