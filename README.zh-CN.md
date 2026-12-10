# 让 AI 把工作做好

[English](README.md)

面向研究、工程、推理、写作与长程任务的 Agent 工作方法、知识和提示词。

研究与实验、工程与设计、调查与推理、规划与判断、写作与教学、工具使用、长程工作、几个 agent 做同一个目标、自己改进自己的系统。

## 开始使用

先读 [SKILL.md](SKILL.md)，中文对照在 [zh/core.md](zh/core.md)。核心文件说明各类情形对应哪些参考，工作时按需读取。

作为 Skill 使用时，把仓库放进 Agent 的 skills 目录，文件夹名为 `make-ai-better/`，保留 `SKILL.md`、`references/` 和 `zh/` 的相对位置。[下载仓库](https://github.com/Eidolve/Make-AI-Better/archive/refs/heads/main.zip)。

## 内容

| 路径 | 内容 |
|---|---|
| `SKILL.md` | 核心指导与参考入口 |
| `references/` | 25 份英文指南 |
| `zh/` | 核心文件与指南的中文对照 |
| `connect/server.py` | 读取同一套指导内容的 MCP 服务 |
| `plugin.json` | 面向宿主的 Skill、知识和 MCP 入口 |
| `prompts/` | 中英文系统提示词、动作提示词和团队提示词 |
| `INTEGRATION.zh-CN.md` | 两套 Skill 与提示词的配合方式 |

## MCP 与插件

MCP 服务使用 Python 3.10+，无需额外安装依赖：

```bash
python connect/server.py
```

在 MCP 客户端加入以下配置，把路径改成本地仓库位置：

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

`list_guides` 按主题和语言查找指导，`read_guide` 读取选定文件。同一套内容也作为 MCP 资源提供；`make-ai-better` 提示入口把核心指导与给定任务一起返回。

支持导入 `plugin.json` 的宿主填写 `RESEARCH_PYTHON` 和 `PACKAGE_ROOT`。共享提示词放置方式见[接入说明](INTEGRATION.zh-CN.md)。

## 配套项目

- [人机协作](https://github.com/Eidolve/Human-AI-Collaboration)：配套 Skill。
- [模型可解释性实验室](https://github.com/Eidolve/Model-Interpretability-Lab)：研究模型机制、上下文、行为和 Agent 的实际表现。

## 许可

[MIT](LICENSE)。
