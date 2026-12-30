"""Serve the skill and its references over MCP stdio; Python 3.10+."""

import json
from pathlib import Path
import sys

if __package__:
    from . import tools
else:
    import tools

ROOT = Path(__file__).resolve().parents[1]
NAME = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))["name"]


def documents():
    paths = [ROOT / name for name in ("SKILL.md", "START.md", "START.zh-CN.md")]
    for folder in ("references", "zh", "prompts", "book"):
        paths.extend(sorted((ROOT / folder).rglob("*.md")))
    docs = {path.relative_to(ROOT).as_posix(): path for path in paths}
    for lang, prefix in (("en", "practice/"), ("zh", "practice/zh/")):
        for kind in ("corrections", "methods"):
            docs[prefix + kind + ".md"] = (kind, lang)
    return docs


def body_of(item):
    if isinstance(item, Path):
        return item.read_text(encoding="utf-8")
    kind, lang = item
    zh = lang == "zh"
    if kind == "corrections":
        title = "中途纠偏" if zh else "Course corrections"
        rows = [(code, f["title"][lang], "") for code, f in tools.p.FIXES.items()]
    else:
        title = "方法卡" if zh else "Method cards"
        rows = [(code, card["title" if zh else "name"], card["url"]) for code, card in tools.p.CARDS.items()]
    blocks = [f"# {title}"]
    for code, heading, url in rows:
        source = f"\n\n<{url}>" if url else ""
        body = tools.p.TEXT[code][lang]
        if kind == "methods":
            card = tools.p.CARDS[code]
            sample = card["sample" if zh else "sample_en"]
            body = f"{card[lang]}\n\n> {sample}"
        blocks.append(f"## {code} · {heading}\n\n{body}{source}")
    return "\n\n".join(blocks)


def listing(query="", language=None):
    rows = []
    for key, path in documents().items():
        chinese = key.startswith("zh/") or "/zh/" in key or key.endswith(".zh-CN.md")
        if language and (language == "zh-CN") != chinese:
            continue
        body = body_of(path)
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
    return body_of(available[path])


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
        ] + tools.listing()}
    if method == "tools/call":
        args = params.get("arguments") or {}
        try:
            if params["name"] == "list_guides":
                value = {"guides": listing(args.get("query", ""), args.get("language"))}
            elif params["name"] == "read_guide":
                value = {"path": args["path"], "text": read(args["path"])}
            elif params["name"] in tools.ENTRIES:
                value = tools.call(params["name"], args)
            else:
                raise ValueError("Unknown tool")
            return {"content": [{"type": "text", "text": json.dumps(value, ensure_ascii=False)}],
                    "structuredContent": value, "isError": False}
        except (KeyError, TypeError, ValueError, OverflowError) as error:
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
