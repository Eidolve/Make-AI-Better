# Make AI Better

[中文](README.zh-CN.md)

Skills and knowledge for research, engineering, reasoning, writing, and long-horizon agent work.

Research and experiments; engineering and design; investigation and reasoning; decisions; writing and teaching; tools; long-running work; several agents on one goal; systems that improve themselves.

## Start

Read [SKILL.md](SKILL.md). It connects each situation to the relevant reference. Load the references the task needs.

To use it as a skill, copy this repository into your agent's skills directory as `make-ai-better/`. Keep `SKILL.md`, `references/`, and `zh/` together. [Download the repository](https://github.com/Eidolve/Make-AI-Better/archive/refs/heads/main.zip).

## Contents

| Path | Content |
|---|---|
| `SKILL.md` | Core guidance and reference map |
| `references/` | 25 guides in English |
| `zh/` | Chinese counterparts of the core and guides |
| `connect/server.py` | MCP access to the same guidance |
| `plugin.json` | Skill, knowledge, and MCP entry points for a host |
| `prompts/` | System, action, and team prompts, in English and Chinese |
| `INTEGRATION.md` | How the two skills and their prompts work together |

## MCP and plugins

The MCP server uses Python 3.10+ with no extra packages:

```bash
python connect/server.py
```

Register it in an MCP client, replacing the path with your local repository path:

```json
{
  "mcpServers": {
    "make-ai-better": {
      "command": "python",
      "args": [
        "-B",
        "/absolute/path/make-ai-better/connect/server.py"
      ]
    }
  }
}
```

`list_guides` finds documents by topic and language; `read_guide` reads a selected document. The same documents are available as MCP resources, and the `make-ai-better` prompt supplies the core guidance with an optional task.

Hosts that import `plugin.json` supply `RESEARCH_PYTHON` and `PACKAGE_ROOT`. [Integration guide](INTEGRATION.md) explains where the shared prompts belong in an agent runtime.

## Related projects

- [Human–AI Collaboration](https://github.com/Eidolve/Human-AI-Collaboration): the companion skill.
- [Model Interpretability Lab](https://github.com/Eidolve/Model-Interpretability-Lab): experiments on model mechanisms, context, behavior, and agent performance.

## License

[MIT](LICENSE).
