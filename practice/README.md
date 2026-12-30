# Compose instructions for the current task

[Handbook](../book/methods.md) · [Native clients](../sdk/README.md) · [Full prompts](../book/prompts.md)

[中文](README.zh-CN.md) · [Offline page](../web/index.html) · [Field prompts](../prompts/fieldwork.md)

```bash
python connect/practice.py "The new method works but the explanation fails" --aim discover --object data --focus resume gap check --fix F14 --json
```

The original request is kept intact. The result names the chosen aim, subject and mode, then lists additions under `used` and `omitted`. Copy `prompt` into the conversation. Omit `--json` for plain text.

## What changes the prompt

- Pick the **current** purpose. A single project might go from discovery to implementation to explanation. Compose again when the purpose changes. Do not concatenate old drafts.
- The subject controls what counts as progress. The same `gap` instruction seeks a missing implication in a proof, a lost distinction in an interface or a source of drift in a measurement.
- One mode decides who takes the initiative. `direct` requests work, `explain` keeps it advisory, `coach` leaves the key step to the learner, `listen` leaves space for the person, and `maintain` prioritizes restoration. These choices limit the additions offered. For an explanation followed by practice, use two turns.
- Choose several complementary emphases and corrections if they help. For example, `resume prior gap` recovers prior findings, checks apparent duplication and tackles the unsupported step. The full menu is available with `--help`. Codes and numbers are in [corrections](corrections.json) and the [library](library.json).
- Automatic suggestions use ordered Chinese and English phrase matches. Explicit settings take precedence. Check negation, reported speech, tasks with several goals and unfamiliar terminology. Use `--focus` with no following values to turn off suggested emphases. Selection filters known conflicts among supplied instructions. It cannot resolve contradictions inside arbitrary user text.

## Python and MCP

From the repository root:

```python
from connect.practice import frame, rescue, breakthrough

prompt = frame("I am working on a theorem.", "discover", "formal", "direct",
               focus=["prior", "gap"], methods=[7, 93])
assert "93" in prompt["omitted"]  # Blocking an experiment does not prove a theorem.
print(rescue("The new abstract looks similar.", suspect_pathology=["F04"])["prompt"])
assert breakthrough("Repeated decoding", 100, baseline=200, unit="s")["budget"] == 2
```

Start [the stdio server](../README.md) and use `tools/list` for the exact argument types and choices. All tools return local data. Supply `"language":"zh-CN"` for Chinese prompts. Keep the task text in the language you want to send.

| Tool | Example arguments |
|---|---|
| `list_guides` | `{"query":"proof","language":"en"}` |
| `read_guide` | `{"path":"practice/corrections.md"}` |
| `frame_mission` | `{"raw_request":"Find the missing step","domain_object":"formal","focus":["gap"],"methods":[7]}` |
| `diagnose_and_rescue` | `{"trajectory_summary":"The same failure keeps returning","suspect_pathology":["F06","F12"]}` |
| `derive_scale_breakthrough` | `{"current_bottleneck":"decoding","target_multiplier":100,"baseline":200,"unit":"s"}` |
| `extract_canonical_mechanism` | `{"problem_tension":"The voices sound alike","domain_object":"language"}` |
| `audit_completion_and_anti_goodhart` | `{"deliverable":"A survey","verification_evidence":"Only abstracts were read","domain_object":"data"}` |

The budget applies to cost or duration at fixed quality and workload. It says nothing about feasibility. The last tool proposes a check, leaves `verified` false and never opens a caller-supplied path. The original `make-ai-better` prompt and `guide://make-ai-better/` resources remain available.

## Editing

[guidance.json](guidance.json) holds bilingual choices, wording and scope. [corrections.json](corrections.json) pairs a behavior to stop with a replacement. [library.json](library.json) holds examples, prompts and methods. Empty lists of aims or objects are unrestricted on that dimension. A further mode filter applies. Source links are reading leads. Wording and examples are adaptations, and some cards are original suggestions.

[practice.py](../connect/practice.py) builds the selection plans. Edit the HTML around the embedded library, never its generated JSON. After editing the source material, prompts or routing, use Node 24 and Python 3.10+ to rebuild the books, page and shared catalog.

```bash
node book/publish.mts
python -B web/build.py
python -B -m unittest discover -s tests
```

These checks verify the composer and server. Use [paired tasks](../evaluation/README.md) to study actual behavior.
