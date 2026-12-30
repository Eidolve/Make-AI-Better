# Make AI Better

[中文 · 善用 AI](README.zh-CN.md)　[Read the handbook](book/judgment.md)　[Download the offline edition](https://github.com/Eidolve/Make-AI-Better/raw/refs/heads/main/web/index.html)　[Agent integration](INTEGRATION.md)

**If this step worked perfectly, what would still be hard?**

Someone asks an assistant to speed up a solver by 100×. Of the 100 seconds per run, solving takes 80. Reading and preparing the input takes 20. Even an instantaneous solver buys at most 5× overall.

Do we need to read the input again? A designer editing one region of the same picture may benefit most from a way to recompute only what changed.

This handbook brings together methods from science, engineering, teaching, writing and design. Read a worked example, follow a question to a method or send a prompt with your own material.

## Start with a problem

| Situation | Method | Ready to use |
|---|---|---|
| I cannot quite say what I want | [How to ask](START.md) · [Use a draft](book/methods.md#m66) | [Try two treatments](book/methods.md#t11) |
| Which question deserves years of work? | [Hamming’s questions](book/methods.md#m1) · [Opportunity cost](book/methods.md#m3) | [Choose a direction](book/prompts.md#p5) |
| A paper seems to have done it already | [Check equivalence](book/methods.md#m50) | [Read the closest work](book/prompts.md#p6) |
| The method works but the explanation fails | [Strong inference](book/methods.md#m13) · [Long tails](book/methods.md#m172) | [Derivation](book/prompts.md#p7) · [Experiment](book/prompts.md#v1) |
| Every change touches half the system | [High cohesion, low coupling and deep modules](book/judgment.md#high-cohesion-low-coupling-and-deep-modules) | [System design](book/prompts.md#p11) |
| One part is fast but the job is still slow | [Amdahl’s law](book/methods.md#m37) · [Work backward](book/methods.md#m170) | [Orders of magnitude](book/prompts.md#p12) |
| Only one shift can make the prototype work | [What experts notice](book/judgment.md#teaching-a-system-what-an-expert-notices) | [Experiments](book/prompts.md#p9) · [Production](book/prompts.md#p14) |
| Every sentence is correct and the piece falls flat | [Dialogue](book/judgment.md#what-a-line-of-dialogue-leaves-unsaid) · [Learn from great work](book/methods.md#t30) | [Write a scene](book/prompts.md#p17) · [Design a page](book/prompts.md#p18) |
| I understood the explanation but cannot solve a new problem | [A useful mistake](book/judgment.md#a-useful-mistake) | [Explanation](book/prompts.md#p19) · [Practice](book/prompts.md#p20) |
| Other people depend on the decision | [When choices reverse](book/methods.md#t13) · [Who is left out?](book/methods.md#t24) | [Decide](book/prompts.md#p15) · [Coordinate](book/prompts.md#p16) · [Support](book/prompts.md#p22) · [Experience](book/prompts.md#p24) |

## When work has gone off course

```text
Return to my request, the changes we agreed on and the work itself. Where did a tentative method take the place of the goal? Which conclusions depend on a guess repeated as fact? Keep independent findings and remove restrictions that no longer apply.

If this approach succeeded completely, what would still be hard? If an unexpected result matters more than the original plan, compare it with the strongest prior work. What can we now explain? Who can do something for the first time? Never compare the known difficulties of a mature approach with the imagined benefits of a new one.

Work forward from reliable results and backward from the goal. Locate the precise step where the two fail to meet. If several approaches stall there, examine their shared premise. Change the representation, construction or way of working. Supply the missing step and use the result to decide where to go next.

Do not lower the goal, cherry-pick evidence or change your mind on the strength of my tone or one run. Do what you can now. Carry the work past the retrospective and the plan.
```

## Read or assemble prompts

[12 worked examples](book/judgment.md) · [30 questions and 180 methods](book/methods.md) · [24 full prompts](book/prompts.md) · [Short prompts and fixes](book/quick.md) · [12 paired exercises](book/pairs.md)

[General prompt](prompts/system-prompt.md) · [Field prompts](prompts/fieldwork.md) · [48 practical moves](references/moves.md) · [Guides by field](SKILL.md)

Download [web/index.html](https://github.com/Eidolve/Make-AI-Better/raw/refs/heads/main/web/index.html) and open it in a browser. Use the suggestions or select passages across chapters, rearrange and copy them together. Input stays on the page.

## Build and study agents

- [Skill and MCP](INTEGRATION.md) covers where to place guidance and how to retrieve it.
- [Python](practice/README.md) · [TypeScript, Rust, C and C++](sdk/README.md) support local bilingual lookup, free selection and task-specific composition.
- [Paired experiments](evaluation/README.md) vary a decisive fact or incidental wording and examine the resulting actions and outcomes.

[Human–AI Collaboration](https://github.com/Eidolve/Human-AI-Collaboration) · [Model Interpretability Lab](https://github.com/Eidolve/Model-Interpretability-Lab) · [MIT license](LICENSE)
