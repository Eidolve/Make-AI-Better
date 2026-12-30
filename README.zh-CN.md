# 善用 AI

[English](README.md) · [怎样开口](START.zh-CN.md) · [直接复制提示词](prompts/zh/fieldwork.md) · [下载离线版](https://github.com/Eidolve/Make-AI-Better/raw/refs/heads/main/web/index.html)

一份证明卡在最后一步。请 AI 协作，就让它尝试构造反例，补齐推导或指出命题错在哪里。想自己练习，就让它给一个提示，等你再试。如果卡住的是仪器读数与理论预测之间的差异，要做的又是另一件事。

**想做成什么，面对什么材料，关键一步由谁来做？** 这套中英双语的提示词、方法和工具，帮你把这些区别落实到下一步行动。

## 从手头的事开始

- **还不知道怎么问。** 看[怎样开口](START.zh-CN.md)。把你想办成的事和一份看得出困难的原件交给 AI。
- **有具体工作要做。** 从 [19 段任务提示词](prompts/zh/fieldwork.md)里选一段。涵盖研究、工程、实验、生产、创作、设计、学习、照料、决策和评测。
- **工作已经开始，却在原地打转。** 查[48 项做法](zh/moves.md)，或把下面这段话发到原会话。
- **想组合多条提示词。** 在 [web/index.html](web/index.html) 页面点右上方下载原始文件，保存后用浏览器打开。写下目标，查看并调整页面建议的目的、对象和协作方式。输入留在本页，离线可用。

> 回到我最初的目标和后来明确作出的修改。对照原件，找出目前最可靠的成果，保留仍然成立的部分。哪一步开始依赖未经核实的假设？如果两条路线难分高下，让它们在相当的条件下解决同一个难题。现在就做最能分出高下的那一步，把结果用回原任务。禁止为了收尾降低要求，禁止凭感觉反复换路，别停在复盘上。

离线版还保留了 180 张方法卡及其示例和来源线索、24 条快速提示、24 组完整示例、24 组纠偏指令和 12 组对照练习。示例供阅读，不会混入生成的提示词。

## 接入自己的 AI 系统

| 入口 | 用法 |
|---|---|
| [SKILL.md](SKILL.md) 和[中文指南](zh/core.md) | 将仓库放进系统的技能目录，文件夹命名为 `make-ai-better/`。按工作需要读取对应指南。 |
| [运行中的提示词](prompts/zh/) | 在智能体需要做特定决定时，提供与当下相关的提示。 |
| [本地组合工具](practice/README.zh-CN.md) | 离线网页、命令行和 Python 使用同一套选取规则。 |
| [MCP 服务](connect/server.py) | 检索指南、组织任务、纠正方向、倒推性能预算、借鉴范例、检查结果还有什么缺口。 |
| [行为对照实验](evaluation/README.zh-CN.md) | 分别改变关键条件和无关信息，观察判断、产出和工具操作怎样变化。 |

使用 Python 3.10 及以上版本，无需额外安装依赖。在仓库根目录试运行以下命令。

```bash
python connect/practice.py "证明卡在最后一步" --lang zh-CN --object formal --focus gap
python connect/practice.py "同一份证明，先让我试" --lang zh-CN --object formal --mode coach
python evaluation/run.py demo
```

使用 MCP 时，把下方路径改成本地仓库的绝对路径。支持 [plugin.json](plugin.json) 的宿主需提供 `RESEARCH_PYTHON` 和 `PACKAGE_ROOT`。提示词的放置与团队协作见[接入说明](INTEGRATION.zh-CN.md)。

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

工具生成工作建议。它不会代你调用模型、操作设备或核实成果。是否有助于你的任务，需要用实际产出比较。

[人机协作](https://github.com/Eidolve/Human-AI-Collaboration) · [模型可解释性实验室](https://github.com/Eidolve/Model-Interpretability-Lab) · [MIT 许可](LICENSE)
