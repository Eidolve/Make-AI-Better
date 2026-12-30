# Make AI Better

[简体中文 · 善用 AI](README.zh-CN.md) · [Start with a task](START.md) · [Prompts to copy](prompts/fieldwork.md) · [Download the offline guide](https://github.com/Eidolve/Make-AI-Better/raw/refs/heads/main/web/index.html)

What part of the work should AI take on, and what would a good result change? This is a bilingual collection of working methods, prompts and local tools for people and AI agents.

Take a proof with a missing step. A collaborator should try to break the implication, then prove it or show where it fails. A tutor should leave that step to the learner. If the problem is a gap between a measurement and a prediction, the next move is different again. **Choose the purpose, the subject and who should take the next step.**

## Use it now

- **You have a task.** [Start with what you want to accomplish](START.md). One sentence and a useful example can be enough.
- **You have a difficult project.** Choose from [19 prompts](prompts/fieldwork.md) for research, building systems, experiments, production, writing, design, care, decisions and evaluation.
- **The work is stuck.** Look up [48 moves](references/moves.md) by situation. For a fresh start inside a long conversation, send the passage below.
- **You want to combine methods.** Download [web/index.html](web/index.html) with GitHub’s **Download raw file** button, then open it in your browser. It works offline. The page suggests a starting point from wording, shows its choices and lets you change them. Your task stays on the page.

> Return to my goal and its latest revisions. Check the strongest result against the original material. Keep what works. Find the first step that depends on an unsupported assumption. If two routes compete, make them face the same hard case under comparable conditions. Do the work that would settle the difference and bring the result back to the original task. Do not lower the goal, keep switching on hunches or stop at a review.

The offline library includes 180 method cards with examples and selected sources, 24 quick prompts, 24 extended prompts, 24 course corrections and 12 paired situations. Examples are for reading. They stay out of generated prompts.

## For agents and developers

| Entry | Use |
|---|---|
| [SKILL.md](SKILL.md) and [guides](references/) | Copy the repository into a skill directory as `make-ai-better/`. Read the core, then the relevant guide. |
| [Runtime prompts](prompts/) | Put a short instruction where the agent makes the corresponding decision. |
| [Local composer](practice/README.md) | Use the same selection rules from Python, a terminal or the offline page. |
| [MCP server](connect/server.py) | Browse guides, frame a task, recover stalled work, derive a performance budget, learn from an exemplar or check what still needs proving. |
| [Behavioral comparisons](evaluation/README.md) | Change a decisive fact, then a distracting detail. Compare decisions, outputs and tool use separately. |

Python 3.10+ and the standard library are sufficient. From the repository root, try:

```bash
python connect/practice.py "My proof is missing a step" --object formal --focus gap
python connect/practice.py "Same proof. Let me try first." --object formal --mode coach
python evaluation/run.py demo
```

For MCP, replace the absolute path in this client configuration. Hosts that read [plugin.json](plugin.json) supply `RESEARCH_PYTHON` and `PACKAGE_ROOT`. See [integration](INTEGRATION.md) for prompt placement and team work.

```json
{
  "mcpServers": {
    "make-ai-better": {
      "command": "python",
      "args": ["-B", "/absolute/path/make-ai-better/connect/server.py"]
    }
  }
}
```

The tools generate guidance. They do not call a model, operate equipment or verify a claim on your behalf. Evaluate the result on your own tasks before inferring a performance gain.

[Human–AI Collaboration](https://github.com/Eidolve/Human-AI-Collaboration) · [Model Interpretability Lab](https://github.com/Eidolve/Model-Interpretability-Lab) · [MIT license](LICENSE)
