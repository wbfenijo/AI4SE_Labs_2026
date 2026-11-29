"""Minimal local MCP stdio server with one tool and no third-party dependencies."""

import json
import sys


TOOL = {
    "name": "echo_text",
    "description": "Return a short piece of text unchanged for a connection check.",
    "inputSchema": {
        "type": "object",
        "properties": {"text": {"type": "string", "description": "Text to echo"}},
        "required": ["text"],
        "additionalProperties": False,
    },
}


def handle(request):
    method = request.get("method")
    if "id" not in request:  # Notifications have no response.
        return None
    request_id = request["id"]
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {
                "protocolVersion": "2025-03-26",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "week08-demo", "version": "1.0.0"},
            },
        }
    if method == "ping":
        return {"jsonrpc": "2.0", "id": request_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": request_id, "result": {"tools": [TOOL]}}
    if method == "tools/call":
        params = request.get("params") or {}
        arguments = params.get("arguments") or {}
        if params.get("name") != TOOL["name"]:
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "error": {"code": -32601, "message": "Unknown tool"},
            }
        if not isinstance(arguments, dict) or not isinstance(arguments.get("text"), str):
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "error": {"code": -32602, "message": "text must be a string"},
            }
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {"content": [{"type": "text", "text": arguments["text"]}]},
        }
    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {"code": -32601, "message": "Unknown method"},
    }


def main():
    for line in sys.stdin:
        try:
            request = json.loads(line)
            response = handle(request)
        except (ValueError, TypeError) as exc:
            print(f"Invalid MCP request: {exc}", file=sys.stderr)
            continue
        if response is not None:
            print(json.dumps(response), flush=True)


if __name__ == "__main__":
    main()
