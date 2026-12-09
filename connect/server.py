"""Serve the skill and its references over MCP stdio; Python 3.10+."""

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))["name"]


def documents():
    paths = [ROOT / "SKILL.md"]
    for folder in ("references", "zh", "prompts"):
        paths.extend(sorted((ROOT / folder).rglob("*.md")))
    return {path.relative_to(ROOT).as_posix(): path for path in paths}


def listing(query="", language=None):
    rows = []
    for key, path in documents().items():
        chinese = key.startswith("zh/") or "/zh/" in key
        if language and (language == "zh-CN") != chinese:
            continue
        body = path.read_text(encoding="utf-8")
        if not all(word in (key + " " + body).casefold() for word in query.casefold().split()):
            continue
        title = next((line.lstrip("# ") for line in body.splitlines() if line.startswith("# ")), key)
        rows.append({"path": key, "title": title, "language": "zh-CN" if chinese else "en",
                     "uri": f"guide://{NAME}/{key}"})
    return rows


def read(path):
    available = documents()
    if path not in available:
        raise ValueError("Choose a path returned by list_guides")
    return available[path].read_text(encoding="utf-8")


def dispatch(method, params):
    if method == "initialize":
        supported = {"2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25"}
        wanted = params.get("protocolVersion")
        return {"protocolVersion": wanted if wanted in supported else "2025-06-18",
                "serverInfo": {"name": NAME, "version": "1.0.0"},
                "capabilities": {"tools": {}, "resources": {}, "prompts": {}},
                "instructions": "Read SKILL.md for the overview, then load references relevant to the task."}
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": [
            {"name": "list_guides", "description": "Find guidance by topic and language.",
             "inputSchema": {"type": "object", "properties": {"query": {"type": "string"},
                 "language": {"type": "string", "enum": ["en", "zh-CN"]}}, "additionalProperties": False},
             "annotations": {"readOnlyHint": True}},
            {"name": "read_guide", "description": "Read the skill, a reference, or a prompt by its listed path.",
             "inputSchema": {"type": "object", "properties": {"path": {"type": "string"}},
                 "required": ["path"], "additionalProperties": False},
             "annotations": {"readOnlyHint": True}}
        ]}
    if method == "tools/call":
        args = params.get("arguments") or {}
        try:
            if params["name"] == "list_guides":
                value = {"guides": listing(args.get("query", ""), args.get("language"))}
            elif params["name"] == "read_guide":
                value = {"path": args["path"], "text": read(args["path"])}
            else:
                raise ValueError("Unknown tool")
            return {"content": [{"type": "text", "text": json.dumps(value, ensure_ascii=False)}],
                    "structuredContent": value, "isError": False}
        except (KeyError, ValueError) as error:
            return {"content": [{"type": "text", "text": str(error)}], "isError": True}
    if method == "resources/list":
        return {"resources": [{"uri": row["uri"], "name": row["title"], "mimeType": "text/markdown"}
                              for row in listing()]}
    if method == "resources/templates/list":
        return {"resourceTemplates": []}
    if method == "resources/read":
        prefix = f"guide://{NAME}/"
        uri = params["uri"]
        if not uri.startswith(prefix):
            raise ValueError("Unknown resource")
        return {"contents": [{"uri": uri, "mimeType": "text/markdown", "text": read(uri[len(prefix):])}]}
    if method == "prompts/list":
        return {"prompts": [{"name": NAME, "description": "Apply the skill to a task.",
                             "arguments": [{"name": "task", "description": "The work to do", "required": False}]}]}
    if method == "prompts/get":
        if params["name"] != NAME:
            raise ValueError("Unknown prompt")
        task = (params.get("arguments") or {}).get("task", "")
        body = read("SKILL.md") + ("\n\n" + task if task else "")
        return {"messages": [{"role": "user", "content": {"type": "text", "text": body}}]}
    raise NotImplementedError("Unknown method: " + method)


def main():
    for stream in (sys.stdin, sys.stdout):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    for line in sys.stdin:
        message = None
        try:
            message = json.loads(line)
            if "id" not in message:
                continue
            result = dispatch(message["method"], message.get("params") or {})
            reply = {"jsonrpc": "2.0", "id": message["id"], "result": result}
        except Exception as error:
            code = -32700 if isinstance(error, json.JSONDecodeError) else -32601 if isinstance(error, NotImplementedError) else -32602
            reply = {"jsonrpc": "2.0", "id": message.get("id") if isinstance(message, dict) else None,
                     "error": {"code": code, "message": str(error)}}
        print(json.dumps(reply, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
