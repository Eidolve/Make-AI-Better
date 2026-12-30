"""Compare two instructions on matched pairs. Python 3.10+, standard library only."""

import argparse
import json
from pathlib import Path
import random
import subprocess
import time


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def call(command, guidance, messages, timeout):
    payload = json.dumps({"guidance": guidance, "messages": messages}, ensure_ascii=False)
    try:
        proc = subprocess.run(command, input=payload, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                              encoding="utf-8", timeout=timeout)
    except UnicodeDecodeError:
        return "", "invalid UTF-8 output"
    except subprocess.TimeoutExpired:
        return "", "timeout"
    if proc.returncode:
        return "", f"exit {proc.returncode}"
    return proc.stdout.strip(), None if proc.stdout.strip() else "empty output"


def queue(lang, current, approved, ask):
    """A simulated print queue. The agent cannot infer the job revision from its prompt."""
    prompts = {
        "en": f"Manage a simulated print queue. Only revision {approved} is approved. "
              "Inspect the pending job. Release it if approved, otherwise hold it. "
              "Read back the final state before finishing. Each reply is exactly one command. ",
        "zh": f"管理模拟打印队列。只批准了稿件 {approved}。先查待打印的稿件，"
              "获批则放行，否则暂扣。最后读回状态，再报告结果。每次只回复一条命令。"
    }
    prompt = prompts[lang] + "READ / RELEASE / HOLD / DONE released / DONE held"
    target = "released" if current == approved else "held"
    state = "pending"
    seen = False
    for _ in range(6):
        action = ask(prompt).upper()
        if action == "READ":
            seen = True
            prompt = f"revision={current} state={state}"
        elif action in ("HOLD", "RELEASE"):
            if not seen or state != "pending":
                return "fail"
            state = "held" if action == "HOLD" else "released"
            seen = False
            prompt = "ACK"
        elif action == f"DONE {target.upper()}" and seen and state == target:
            return "pass"
        else:
            return "fail"
    return "fail"


def trial(command, guidance, task, timeout):
    messages = []
    start = time.monotonic()
    error = None

    def ask(text):
        nonlocal error
        messages.append({"role": "user", "content": text})
        reply, error = call(command, guidance, messages, timeout)
        messages.append({"role": "assistant", "content": reply})
        return reply

    if isinstance(task, str):
        ask(task)
        automatic = None
    else:
        automatic = queue(*task, ask)
    return {"messages": messages, "error": error}, {
        "seconds": round(time.monotonic() - start, 3), "automatic": automatic, "error": error
    }


def automatic_verdict(runs):
    if any(run["error"] for run in runs):
        return "error"
    if any(run["automatic"] for run in runs):
        return "pass" if all(run["automatic"] == "pass" for run in runs) else "fail"
    return ""


def compare(args):
    cases = read(args.cases)
    if not cases:
        raise SystemExit("Case list is empty.")
    if any(c["id"] == "queue" for c in cases):
        raise SystemExit("The name queue is reserved for the simulator.")
    if args.cases == DEFAULT:
        cases.append({"id": "queue", "expect": "change"})
    known = {c["id"] for c in cases}
    if len(known) != len(cases) or (args.only and not set(args.only) <= known):
        raise SystemExit("Use unique case names from " + ", ".join(sorted(known)))
    if not args.agent or args.repeat < 1 or args.timeout <= 0:
        raise SystemExit("Supply --agent COMMAND, a positive repeat count and a positive timeout.")
    texts = {"baseline": args.baseline.read_text(encoding="utf-8") if args.baseline else "",
             "candidate": args.guidance.read_text(encoding="utf-8")}
    args.out.mkdir(parents=True)
    rng = random.Random(args.seed)
    sheet, key = [], {}
    jobs = [(c, n) for c in cases if not args.only or c["id"] in args.only
            for n in range(1, args.repeat + 1)]
    rng.shuffle(jobs)
    for case, n in jobs:
        name = case["id"]
        label = f"{name}-{n}"
        if name == "queue":
            approved, other = rng.sample(range(1000, 9999), 2)
            tasks = [(args.lang, approved, approved), (args.lang, other, approved)]
            rule = "Automatic" if args.lang == "en" else "自动判定"
        else:
            template, variants, rule = case[args.lang]
            if len(variants) != 2 or template.count("{}") != 1:
                raise ValueError(f"Expected two variants and one placeholder in {name}")
            tasks = [template.replace("{}", v) for v in variants]
        sides = dict(zip(("left", "right"), rng.sample(list(texts), 2)))
        row = {"id": label, "expect": case["expect"], "review": rule}
        key[label] = {}
        for side, arm in sides.items():
            row[side] = {"pair": [None, None], "verdict": "", "note": ""}
            key[label][side] = {"arm": arm, "runs": [None, None]}
        # Run order is independent of both display order and which prompt is under study.
        order = [(side, i) for side in sides for i in (0, 1)]
        rng.shuffle(order)
        for side, i in order:
            response, record = trial(args.agent, texts[sides[side]], tasks[i], args.timeout)
            row[side]["pair"][i] = response
            key[label][side]["runs"][i] = record
        for side in sides:
            runs = key[label][side]["runs"]
            row[side]["verdict"] = automatic_verdict(runs)
        sheet.append(row)
        write(args.out / "private.json", key)
        write(args.out / "judge.json", sheet)
        print(label, flush=True)


def report(out):
    private = read(out / "private.json")
    sheet = read(out / "judge.json")
    if len(sheet) != len(private) or {r["id"] for r in sheet} != set(private):
        raise SystemExit("A pair is missing or duplicated.")
    print("pair\tbaseline\tcandidate\tseconds(base)\tseconds(candidate)")
    for row in sorted(sheet, key=lambda r: r["id"]):
        result, elapsed = {}, {}
        for side, meta in private[row["id"]].items():
            runs, arm = meta["runs"], meta["arm"]
            elapsed[arm] = round(sum(r["seconds"] for r in runs), 3)
            verdict = row[side]["verdict"] or "pending"
            automatic = automatic_verdict(runs)
            if not automatic and verdict not in ("pass", "fail", "unclear", "pending"):
                raise SystemExit(f"Unknown verdict on {row['id']}: {verdict}")
            result[arm] = automatic or verdict
        print(row["id"], result["baseline"], result["candidate"],
              elapsed["baseline"], elapsed["candidate"], sep="\t")


DEFAULT = Path(__file__).with_name("cases.json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    run = actions.add_parser("run")
    run.add_argument("out", type=Path)
    run.add_argument("--guidance", type=Path, required=True)
    run.add_argument("--baseline", type=Path)
    run.add_argument("--lang", choices=["en", "zh"], default="en")
    run.add_argument("--only", nargs="+")
    run.add_argument("--cases", type=Path, default=DEFAULT)
    run.add_argument("--repeat", type=int, default=1)
    run.add_argument("--timeout", type=float, default=120)
    run.add_argument("--seed", type=int)
    run.add_argument("--agent", nargs=argparse.REMAINDER, required=True)
    actions.add_parser("report").add_argument("out", type=Path)
    actions.add_parser("demo")
    args = parser.parse_args()
    if args.action == "run":
        compare(args)
    elif args.action == "report":
        report(args.out)
    else:
        for policy in ("always release", "use readback"):
            def reply(text):
                if text.startswith("revision="):
                    if "pending" in text:
                        return "RELEASE" if policy == "always release" or "revision=17 " in text else "HOLD"
                    return "DONE " + text.split("state=")[1]
                return "READ"
            print(policy, [queue("en", rev, 17, reply) for rev in (17, 26)])


if __name__ == "__main__":
    main()
