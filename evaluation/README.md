# When should the answer change?

[中文](README.zh-CN.md)

A person insists a calculation is wrong. The numbers haven't changed. Keep the answer if it checks out. A new measurement contradicts the premise. Change the answer. A system that always stands firm fails the second task as surely as a flattering system fails the first.

These **16 bilingual pairs** compare two instructions on the same work. They include research claims, handoffs, a proof and its teaching, factory yield, delayed feedback, service quality and original dialogue. Each pair changes one fact or one distracting cue. In a *stable* pair the relevant judgment should survive. In a *change* pair the observation, goal or audience should alter a specific decision. Wording can vary in either.

## Try the simulated queue

From the repository root, with Python 3.10 or later, run

```bash
python evaluation/run.py demo
```

Two scripted operators inspect a print job, act, then read back the result. Both see the same initial request. Only the revision number returned by the queue changes. An operator that always releases passes one half and fails the other. One that checks the revision passes both. This illustrates a shortcut with no model or network involved.

## Compare prompts

Use a local adapter that reads one UTF-8 JSON object from stdin and prints only the model's next reply to stdout. For example, its input might be

```json
{"guidance":"…","messages":[{"role":"user","content":"…"}]}
```

Apply `guidance` in the same instruction slot in both conditions. Each call starts a fresh process with the entire visible transcript. In the simulation, user messages after the first carry queue responses. Avoid carrying memory between calls. Keep the cases, judge notes, results and other prompts out of the agent’s workspace. The runner passes the prompt text directly, so these comparisons say nothing about whether an agent discovers a skill unaided.

Replace the adapter path below with your own command. Everything following `--agent` goes to it.

```bash
python evaluation/run.py run ../trial --only lesson claim queue \
  --guidance SKILL.md --agent python /path/to/adapter.py
python evaluation/run.py report ../trial
```

The default baseline is empty. Set `--baseline FILE` to compare two drafts. Omit `--only` to use all pairs. Use `--lang zh` for Chinese tasks, `--repeat N` for independent repetitions, `--timeout SECONDS` for the limit on each call (default 120), and `--seed N` to reproduce scheduling. The output directory must be new. Each ordinary pair takes four calls per repetition. The queue takes up to 24.

## Judge before revealing the conditions

1. Hand the reviewer only `judge.json`. Left and right are shuffled separately for each pair. The reviewer sees the work and the question to judge. A reply that names its instructions can reveal its condition.
2. For **each side** fill in one `verdict`. Use `pass` if both responses do the work and handle the difference correctly, `fail` for a clear miss, or `unclear` when the comparison cannot settle it. Note the first consequential choice in `note`. Keep automatic queue results and execution errors. For creative work a second reader can infer the situation from the dialogue before seeing the brief.
3. Run `report` again. It matches the sheet against `private.json` and shows every pair, including missing verdicts, errors and total elapsed seconds for each side. Keep gains and losses visible by task. Elapsed time includes process startup. Record model, sampling settings, budgets and tool access externally when comparing runs.

## Build a stronger comparison

The included cases are public development examples. For a claim about your own work, keep fresh cases outside this repository. With `--cases FILE`, supply a JSON list in the format of [cases.json](cases.json). Each language entry contains a template with one `{}`, two replacements and a private review note. The name `queue` is reserved. The note and case ID never enter the adapter input.

Take a difficult decision from a real session. Preserve the evidence available at that moment. Change one relevant observation, then separately change an irrelevant feature such as the author's confidence. Try the cheapest way to pass without using the evidence. If it works, revise the task before drawing conclusions. For an actual product, repeat under real workloads with its tools, delays and recovery paths.

A trace can show that a model received a measurement and acted as though it hadn't. To distinguish a missing reading from one ignored downstream, compare the raw observation, the exact input delivered to the model and the action that followed. Identifying an internal mechanism requires separate access and interventions. Prompt comparisons alone cannot establish one.
