# 接入 Make AI Better

[English](INTEGRATION.md) · [多语言示例](sdk/README.zh-CN.md) · [本地组合工具](practice/README.zh-CN.md)

## 选一个合适的入口

| 你的环境 | 接入方式 |
|---|---|
| 普通会话 | [从提示词选一段](book/prompts.zh-CN.md)，或者用[离线网页](https://github.com/Eidolve/Make-AI-Better/raw/refs/heads/main/web/index.html)自由组合 |
| 支持 Skill 的宿主 | 把仓库放到技能目录中的 `make-ai-better/`，保留 [SKILL.md](SKILL.md) 和相邻目录。中文对照见[工作原则](zh/core.md) |
| 自己开发的 Agent 或 Harness | [Python](practice/README.zh-CN.md)、[TypeScript、Rust、C、C++](sdk/README.zh-CN.md) 都可以从应用里直接取用内容 |
| 支持 MCP 的客户端 | 启动下面的本地服务，按关键词检索指南或组装指令 |

这些入口可以单独使用。若宿主已经提供通用原则，优先补当前任务特有的经验。需要处理双方如何共同决策时，还可参考独立的 [Human–AI Collaboration](https://github.com/Eidolve/Human-AI-Collaboration)。

## 哪段话在什么时候有用

写作助手只要知道读者是第一次接触微积分，就能改变讲解次序。写给已经掌握方法的工程师，读者更需要知道近似会在哪里失效。把读者情况留在本次任务中，下一篇文章可以另作选择。

| 出现的时机 | 放什么 | 例子 |
|---|---|---|
| 长期工作 | 需要一直保留的目标、工作原则与真实约束 | [通用提示词](prompts/zh/system-prompt.md) |
| 接受具体任务 | 原件、用途、受众、不可改变的条件 | [怎样开口](START.zh-CN.md) |
| 做重要取舍 | 与这项取舍有关的方法、先例和反例 | [方法手册](book/methods.zh-CN.md) · [按任务深入](prompts/zh/fieldwork.md) |
| 操作或交接 | 这次操作需要的事实、工具反馈、尚未解决的分歧 | [操作提示](prompts/zh/point-of-action.md) · [团队协作](prompts/zh/team.md) |
| 反复失败或过早收尾 | 能改变当前做法的具体纠偏 | [短句与纠偏](book/quick.zh-CN.md#fixes) |

比如研究助手看到一篇相似摘要后准备放弃，先让它核对先例，随后追问缺失的推论。若它已经读完全文，发现两者在特定条件下确实等价，就直接研究剩余条件。重复提醒它再读一遍摘要毫无帮助。

多名助手共同工作时，共享问题、约束和必要原件。要独立比较各方判断，就先分别形成答案再交流。要并行开发，就在分工时约定接口，尽早拿同一个真实任务一起运行。资源上限和访问范围应由运行环境执行。

## 本地 MCP 服务

需要 Python 3.10 或更高版本。把路径替换为仓库的绝对路径。若客户端支持本仓库的 [plugin.json](plugin.json)，设置 `RESEARCH_PYTHON` 和 `PACKAGE_ROOT`。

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

用 `list_guides` 搜索「阿姆达尔」或「独立判断」，从返回列表中选一个路径给 `read_guide`。`frame_mission` 可以根据原始请求组合指令。其余工具用于纠偏、估算成本、寻找参照和复核成果，见[工具示例](practice/README.zh-CN.md)。服务只返回文字与计算结果，不读取宿主任意文件，不替你调用模型。

## 怎样判断它有用

选几件真正做过的事，保留原件和原来的困难。以相同的模型、可用信息、工具和资源分别运行，先遮住提示词版本，再判断工作成果。留意哪一个操作发生了变化，哪个旧问题得以解决，换任务以后有没有新损失。[行为对照实验](evaluation/README.zh-CN.md)提供可复用的题目和一个反馈模拟。
