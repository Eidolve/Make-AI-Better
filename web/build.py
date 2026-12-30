"""Publish the standalone page and native clients from the same selection plans."""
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


def stories(path):
    for chunk in re.split(r"^### ", path.read_text(encoding="utf-8"), flags=re.M)[1:]:
        heading, passage = chunk.split("\n\n", 1)
        body, prompt = passage.split("\n\n> ", 1)
        yield {"title": heading, "story": body.replace("**", "").replace("$", ""),
               "text": prompt.split("\n\n", 1)[0]}


def paired(parser, en, zh):
    return [{"en": a, "zh": b} for a, b in zip(parser(ROOT / en), parser(ROOT / zh), strict=True)]


def data():
    plans = {}
    for keys in itertools.product(*(p.GUIDE[k] for k in p.OPTIONS)):
        route = p.plan(*keys)
        plans["/".join(keys)] = [route["head"], list(route["add"].items()), route["end"]]
    return dict(p.LIBRARY, guide=p.GUIDE, fixes=p.FIXES, plans=plans,
                stories=paired(stories, "book/judgment.md", "book/judgment.zh-CN.md"),
                moves=paired(sections, "references/moves.md", "zh/moves.md"),
                packs=paired(blocks, "prompts/fieldwork.md", "prompts/zh/fieldwork.md"))


def render():
    path = ROOT / "web/index.html"
    head, tail = path.read_text(encoding="utf-8").split('<script id="library" type="application/json">')
    payload = json.dumps(data(), ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return head + '<script id="library" type="application/json">' + payload + "</script>" + tail.split("</script>", 1)[1]


def catalog():
    """Plain UTF-8 records for native clients. Choices stay in practice.plan."""
    lines = []
    def entry(key, en, zh):
        if any("\\n" in s or "\t" in s or "\r" in s for s in (en, zh)):
            raise ValueError(key)
        lines.append("\t".join((key, en.replace("\n", "\\n"), zh.replace("\n", "\\n"))))
    for key, pair in p.TEXT.items():
        entry(key, pair["en"], pair["zh"])
    db = data()
    for card in db["methods"]:
        entry(f'example.{card["id"]}', card["sample_en"], card["sample"])
    for prefix, group in [("prompt","prompts"), ("topic","topics"), ("quick","quick"),
                          ("variant","variations"), ("field","packs"), ("move","moves"), ("story","stories")]:
        for i, item in enumerate(db[group], 1):
            def body(lang):
                value = item[lang]
                if isinstance(value, list):
                    return "\n\n".join(value)
                return value["text"] if isinstance(value, dict) else value
            entry(f"{prefix}.{i}", body("en"), body("zh"))
    # Export requests only. Review notes belong to the evaluator.
    for case in json.loads((ROOT / "evaluation/cases.json").read_text(encoding="utf-8")):
        for index, side in enumerate(("A", "B")):
            tasks = [case[lang][0].replace("{}", case[lang][1][index]) for lang in ("en", "zh")]
            entry(f'pair.{case["id"]}.{side}', *tasks)
    for route, (head, additions, end) in db["plans"].items():
        options = ",".join(k if k == v else f"{k}={v}" for k, v in additions)
        lines.append("\t".join(("@"+route, ",".join(head), options, end)))
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    (ROOT / "sdk/catalog.tsv").write_text(catalog(), encoding="utf-8", newline="\n")
    (ROOT / "web/index.html").write_text(render(), encoding="utf-8")
