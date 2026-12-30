"""Local bilingual prompt selection. The offline page uses plans built here."""
from pathlib import Path
from functools import lru_cache
import argparse
import json
import math
import re

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "practice" / f"{name}.json").read_text(encoding="utf-8"))


GUIDE = load("guidance")
LIBRARY = load("library")
FIXES = {f["id"]: f for f in load("corrections")}
CARDS = {str(c["id"]): c for c in LIBRARY["methods"]}
OPTIONS = ("aim", "object", "mode")


def phrases():
    values = {"explainGap": GUIDE["explainGap"]}
    for kind in OPTIONS + ("focus",):
        for key, row in GUIDE[kind].items():
            for role, pair in row.items():
                if role != "label" and pair["en"]:
                    values[f"{kind}.{key}.{role}"] = pair
    for code, fix in FIXES.items():
        values[code] = {l: " ".join(fix[k][l] for k in ("stop", "do")) for l in ("zh", "en")}
    for code, item in CARDS.items():
        values[code] = {"zh": item["title"] + "　" + item["zh"], "en": item["name"] + " · " + item["en"]}
    return values


TEXT = phrases()


@lru_cache(None)
def _published_passages():
    source = (ROOT / "sdk/catalog.tsv").read_text(encoding="utf-8")
    result = {}
    for row in source.splitlines():
        if not row.startswith("@"):
            key, en, zh = row.split("\t")
            result[key] = en, zh
    return result


def passages(ids, language="en"):
    """Join published handbook passages in the chosen order, without automatic filtering."""
    if language not in ("en", "zh-CN"):
        raise ValueError("Choose en or zh-CN")
    column = 1 if language == "zh-CN" else 0
    items = _published_passages()
    return "\n\n".join(items[str(key)][column].replace("\\n", "\n") for key in ids)


def allowed(field, key, value):
    choices = GUIDE[field].get(key)
    return choices is None or value in choices


@lru_cache(None)
def plan(aim, obj, mode):
    """Resolve who acts before adding subject-specific instructions."""
    for field, key in zip(OPTIONS, (aim, obj, mode)):
        if key not in GUIDE[field]:
            raise ValueError(f"Unknown {field}: {key}")
    head = []
    if mode == "coach":
        head = [f"object.{obj}.coach"]
    elif mode == "explain":
        if aim in ("understand", "decide"):
            head.append(f"aim.{aim}.lead")
        head.append(f"object.{obj}.explain")
    elif mode == "direct":
        if aim != "general" or obj == "general":
            head = [f"aim.{aim}.lead"]
        if obj != "general" or aim in ("general", "discover", "understand"):
            role = "explain" if aim in ("communicate", "understand", "decide", "learn") else "lead"
            head.append(f"object.{obj}.{role}")
    elif mode == "maintain":
        head = ["aim.repair.lead", f"object.{obj}.lead"]
    selection = GUIDE["perMode"][mode]
    add = {}
    for key in selection["focus"]:
        if not allowed("focusObjects", key, obj):
            continue
        if key in ("ambition", "evaluate", "teams") and (aim in GUIDE["nonperformance"] or obj in ("experience", "people")):
            continue
        if key == "teams" and aim == "organize":
            continue
        if mode == "explain" and key == "gap":
            add["gap"] = "explainGap"
            continue
        add[key] = f"object.{obj}.{key}" if key in ("gap", "invent", "check", "taste") else f"focus.{key}.lead"
    for code in selection["corrections"]:
        if aim in ("care", "experience") and code not in ("F02", "F03", "F07", "F23"):
            continue
        if allowed("correctionObjects", code, obj) and allowed("correctionAims", code, aim):
            add[code] = code
    for code, card in CARDS.items():
        if mode == "coach" and code not in ("99", "100", "101", "102", "142"):
            continue
        if mode == "maintain" and code not in ("31", "32", "33", "34", "35", "56", "92", "114"):
            continue
        if mode in ("listen", "explain") or (mode == "direct" and code in ("99", "100", "101", "102", "142")):
            continue
        if (not card["objects"] or obj in card["objects"]) and (not card["aims"] or aim in card["aims"]):
            add[code] = code
    return {"head": head, "add": add, "end": f"mode.{mode}.lead"}


def detect(field, task):
    return [key for key, pattern in GUIDE["patterns"][field].items()
            if re.search(pattern, task, re.I)]


def choose(field, value, task, default="general"):
    if value != "auto":
        return value
    return next(iter(detect(field, task)), default)


def frame(raw_request, aim="auto", domain_object="auto", agency_mode="auto",
          focus=None, corrections=None, methods=None, language="en"):
    if language not in ("en", "zh-CN") or not isinstance(raw_request, str):
        raise ValueError("Supply a text request and language en or zh-CN")
    lang = "zh" if language == "zh-CN" else "en"
    obj = choose("object", domain_object, raw_request)
    aim = choose("aim", aim, raw_request)
    mode = choose("mode", agency_mode, raw_request, GUIDE["defaultMode"].get(aim, "direct"))
    p = plan(aim, obj, mode)
    if focus is None:
        focus = detect("focus", raw_request)
    if any(a is not None and not isinstance(a, list) for a in (methods, focus, corrections)):
        raise ValueError("Use arrays for focus, corrections and methods")
    requested = list(dict.fromkeys(str(k) for k in focus + (corrections or []) + (methods or [])))
    used = [k for k in p["add"] if k in requested]
    parts = p["head"] + [p["add"][k] for k in used] + [p["end"]]
    return {"aim": aim, "domain_object": obj, "agency_mode": mode, "used": used,
            "omitted": [k for k in requested if k not in used],
            "prompt": "\n\n".join(filter(None, [raw_request.strip()] + [TEXT[k][lang] for k in parts]))}


def breakthrough(current_bottleneck, target_multiplier, domain_object="software",
                 baseline=None, unit="s", language="en"):
    """A budget is meaningful here only for a quantity to minimize at fixed quality."""
    nums = [target_multiplier] + ([] if baseline is None else [baseline])
    if any(type(n) not in (float, int) or not math.isfinite(n) or n <= 0 for n in nums) or target_multiplier <= 1:
        raise ValueError("Use a finite multiplier > 1 and, if known, a positive baseline")
    if domain_object not in GUIDE["focusObjects"]["ambition"]:
        raise ValueError("Use a measurable cost such as time per completed task")
    ratio = 1 / target_multiplier
    budget = baseline * ratio if baseline is not None else None
    target = f"{budget:.8g} {unit}" if budget is not None else f"1/{target_multiplier:g}"
    task = (f"在等质量、同一工作量下，把全程成本降到原来的 1/{target_multiplier:g}。当前瓶颈为 {current_bottleneck}"
            if language == "zh-CN" else f"Reduce total cost by a factor of {target_multiplier:g} at fixed quality and workload. Current bottleneck: {current_bottleneck}")
    result = frame(task, "build", domain_object, "direct", ["ambition", "invent", "check"], language=language)
    result.update(budget=budget, unit=unit if budget is not None else None, fraction=ratio)
    if budget is None:
        label = "目标成本 / 原成本" if language == "zh-CN" else "Target cost / original cost"
    else:
        label = "全程预算" if language == "zh-CN" else "Total budget"
    result["prompt"] += f"\n\n{label} ≤ {target}."
    return result


def rescue(trajectory_summary, repeated_errors="", suspect_pathology=None, **options):
    text = "\n".join(filter(None, [trajectory_summary, repeated_errors]))
    if suspect_pathology is None:
        suspect_pathology = detect("issue", text)
    if isinstance(suspect_pathology, str):
        suspect_pathology = [suspect_pathology]
    if repeated_errors and "F12" not in suspect_pathology:
        suspect_pathology = [*suspect_pathology, "F12"]
    out = frame(text, focus=["resume", "gap"], corrections=suspect_pathology, **options)
    return out


def exemplar(problem_tension, domain_object="auto", **options):
    obj = choose("object", domain_object, problem_tension)
    aim = "create" if obj in ("language", "art") else "general"
    res = frame(problem_tension, aim, obj, "direct", ["taste"], **options)
    ids = GUIDE["references"].get(res["domain_object"], [70, 158, 180])
    lang = "zh" if options.get("language") == "zh-CN" else "en"
    res["reading"] = [{"id": i, "name": c["title" if lang == "zh" else "name"],
                       "question": c[lang], "source": c["url"] or None}
                      for i in ids for c in [CARDS[str(i)]]]
    return res


def completion(deliverable, verification_evidence="", **options):
    """Return a proposed check. The server never opens paths supplied by callers."""
    zh = options.get("language") == "zh-CN"
    label = "已有依据" if zh else "Reported evidence"
    text = deliverable
    if verification_evidence:
        text += f"\n{label} — {verification_evidence}"
    out = frame(text, focus=["check"], **options)
    question = ("找一个符合表面指标却没有解决原问题的反例。按原要求检查实际成果，说明还缺什么依据。"
                if zh else "Try to meet the visible metric while failing the real task. Check the work against the original request and identify missing evidence.")
    if "check" in out["used"]:
        out["prompt"] += "\n\n" + question
    out["verified"] = False
    return out


def main():
    parser = argparse.ArgumentParser(description="Compose a prompt locally.")
    parser.add_argument("task")
    parser.add_argument("--lang", choices=("en", "zh-CN"), default="en")
    for k in OPTIONS:
        parser.add_argument("--" + k, choices=["auto", *GUIDE[k]], default="auto")
    parser.add_argument("--focus", nargs="*", choices=list(GUIDE["focus"]))
    parser.add_argument("--fix", nargs="*", choices=list(FIXES))
    parser.add_argument("--method", nargs="*", choices=list(CARDS))
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    result = frame(args.task, args.aim, args.object, args.mode, args.focus, args.fix, args.method, args.lang)
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else result["prompt"])


if __name__ == "__main__":
    main()
