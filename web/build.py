"""Refresh the data block in the standalone page without a web server or bundler."""
import itertools
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from connect import practice as p


def sections(path):
    title = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            title = line[3:]
        elif line.startswith("- **"):
            key, text = line[4:].split("** ", 1)
            yield {"group": title, "title": key, "text": text}


def blocks(path):
    body = path.read_text(encoding="utf-8")
    for m in re.finditer(r"^#{2,3} (.+)\n\n```text\n([\s\S]+?)\n```", body, re.M):
        yield {"title": m[1], "text": m[2]}


def paired(parser, en, zh):
    return [{"en": a, "zh": b} for a, b in zip(parser(ROOT / en), parser(ROOT / zh), strict=True)]


def data():
    plans = {}
    for keys in itertools.product(*(p.GUIDE[k] for k in p.OPTIONS)):
        route = p.plan(*keys)
        plans["/".join(keys)] = [route["head"], list(route["add"].items()), route["end"]]
    return dict(p.LIBRARY, guide=p.GUIDE, fixes=p.FIXES, plans=plans,
                moves=paired(sections, "references/moves.md", "zh/moves.md"),
                packs=paired(blocks, "prompts/fieldwork.md", "prompts/zh/fieldwork.md"))


def render():
    path = ROOT / "web/index.html"
    head, tail = path.read_text(encoding="utf-8").split('<script id="library" type="application/json">')
    payload = json.dumps(data(), ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return head + '<script id="library" type="application/json">' + payload + "</script>" + tail.split("</script>", 1)[1]


if __name__ == "__main__":
    (ROOT / "web/index.html").write_text(render(), encoding="utf-8")
