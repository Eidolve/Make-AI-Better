# Integrating Make AI Better

[中文](INTEGRATION.zh-CN.md) · [Native examples](sdk/README.md) · [Local composer](practice/README.md)

## Choose an entry point

| Environment | What to use |
|---|---|
| A conversation | Pick a [full prompt](book/prompts.md) or combine passages in the [offline edition](https://github.com/Eidolve/Make-AI-Better/raw/refs/heads/main/web/index.html) |
| A host with skills | Place the repository in `make-ai-better/` under the host's skills directory, keeping [SKILL.md](SKILL.md) and the accompanying folders together |
| An agent or harness you build | Call [Python](practice/README.md), [TypeScript, Rust, C or C++](sdk/README.md) directly in the application |
| An MCP client | Launch the local service below to search guides or compose instructions |

Each entry point works on its own. If your host already supplies general principles, consider adding the knowledge specific to the task. For shared decisions, see the separate [Human–AI Collaboration](https://github.com/Eidolve/Human-AI-Collaboration) project.

## Timing the guidance

Knowing that the reader is new to calculus can change the order of an explanation. An engineer familiar with the method may need to know where an approximation breaks down. Keep the audience with the particular assignment so the next one can differ.

| When | What helps | Material |
|---|---|---|
| Throughout a project | Durable goal, working principles and genuine constraints | [General prompt](prompts/system-prompt.md) |
| At the start of a task | Original material, purpose, audience and fixed requirements | [How to ask](START.md) |
| At a consequential choice | Relevant methods, precedents and counterexamples | [Methods](book/methods.md) · [Field prompts](prompts/fieldwork.md) |
| During action or handoff | Current facts, tool feedback, unresolved differences | [Action prompts](prompts/point-of-action.md) · [Team prompts](prompts/team.md) |
| On repeated failure or premature closure | A concrete change to the current approach | [Course corrections](book/quick.md#fixes) |

A research assistant about to abandon an idea after reading an abstract may need to compare the underlying constructions. Once it has established equivalence under particular conditions, investigate the remaining cases. Another reminder to read the abstract adds little.

When agents work together, share the question, constraints and primary material. For independent judgments collect answers before exchanging interpretations. For parallel development agree on interfaces and integrate early on the same real task. Enforce resource and access limits in the runtime.

## Local MCP service

Requires Python 3.10 or later. Replace the example with an absolute path. Hosts supporting this repository's [plugin.json](plugin.json) need `RESEARCH_PYTHON` and `PACKAGE_ROOT`.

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

Search with `list_guides` for “Amdahl” or “independent judgment” and pass one returned path to `read_guide`. Use `frame_mission` to compose guidance for a request. Other tools support course correction, cost estimates, reference selection and review. See [examples](practice/README.md). The service returns text and calculations. It neither opens arbitrary host files nor calls a model.

## Find out whether it helps

Choose work you have actually attempted, including material that made it difficult. Hold model, information, tools and budget fixed. Hide which instruction produced each result before judging the work. Look for a changed action, a problem resolved or a new cost on another task. [Paired experiments](evaluation/README.md) provide reusable cases and a feedback simulation.
