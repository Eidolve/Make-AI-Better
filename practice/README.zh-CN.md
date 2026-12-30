# 为当前任务组合提示词

[按问题读手册](../book/methods.zh-CN.md) · [多语言接入](../sdk/README.zh-CN.md) · [完整提示词](../book/prompts.zh-CN.md)

[English](README.md) · [离线版](../web/index.html) · [任务提示词](../prompts/zh/fieldwork.md)

```bash
python connect/practice.py "新方法有效，但原来的解释不成立" --lang zh-CN --aim discover --object data --focus resume gap check --fix F14 --json
```

程序保留原始请求，在 `used` 和 `omitted` 中列出选中和排除的补充项。把 `prompt` 发到当前会话。去掉 `--json` 就只输出正文。

## 怎样选

- **当前目的。** 同一项目可以先研究、再实现、最后写讲义。目的改变时重新组合，能配合的要求可以一起用，先后才能完成的事要说清顺序。
- **处理对象。** 同样是 `gap`，证明看缺失的蕴含关系，软件看接口丢失的状态区别，实验看读数为何随操作顺序变化。
- **这一步由谁来做。** `direct` 委托完成，`explain` 只解释或建议，`coach` 把关键一步留给学习者，`listen` 倾听陪伴，`maintain` 优先恢复。一次选一种。想先看完整示范再练习，就分两轮。
- **需要加强的地方。** 可以同时选多项。比如 `resume prior gap` 先找回可靠结果，再厘清是否与前人重复，接着补上最缺依据的一步。运行 `--help` 可看选项。[纠偏指令](corrections.json)用 F 编号，[方法卡](library.json)用数字编号。
- **自动建议。** 程序按顺序匹配中英文短语，手动设置优先。含有否定、转述、多个目标或陌生术语时，留意所选项是否符合本意。单写 `--focus`，后面不加选项，可关闭自动建议的加强项。规则能排除库里已知的指令冲突，不能消解用户原话中的所有矛盾。

## Python 与 MCP

在仓库根目录使用以下代码。

```python
from connect.practice import frame, rescue, breakthrough

p = frame("继续证明这个命题。", "discover", "formal", "direct",
          focus=["prior", "gap"], methods=[7, 93], language="zh-CN")
assert "93" in p["omitted"]  # 分区组实验不能补上证明
print(rescue("新论文摘要看起来很像。", suspect_pathology=["F04"], language="zh-CN")["prompt"])
assert breakthrough("重复解码", 100, baseline=200, unit="s")["budget"] == 2
```

[启动本地 stdio 服务](../README.zh-CN.md)后，用 `tools/list` 查看参数类型和可选值。生成中文提示词时加上 `"language":"zh-CN"`。原始任务保留原文。

| 工具 | 参数示例 |
|---|---|
| `list_guides` | `{"query":"证明","language":"zh-CN"}` |
| `read_guide` | `{"path":"practice/zh/corrections.md"}` |
| `frame_mission` | `{"raw_request":"补上缺的一步","domain_object":"formal","focus":["gap"],"methods":[7],"language":"zh-CN"}` |
| `diagnose_and_rescue` | `{"trajectory_summary":"失败后一直换方向","suspect_pathology":["F06","F12"],"language":"zh-CN"}` |
| `derive_scale_breakthrough` | `{"current_bottleneck":"解码","target_multiplier":100,"baseline":200,"unit":"s","language":"zh-CN"}` |
| `extract_canonical_mechanism` | `{"problem_tension":"人物说话都一样","domain_object":"language","language":"zh-CN"}` |
| `audit_completion_and_anti_goodhart` | `{"deliverable":"综述","verification_evidence":"只读到摘要","domain_object":"data","language":"zh-CN"}` |

数量级目标按相同质量、固定工作量下的成本或时长倒推，只说明可用预算。最后一个工具提出检验办法，不打开传入的路径，`verified` 保持为假。原有的 `make-ai-better` 提示入口和 `guide://make-ai-better/` 资源仍然可用。

## 修改内容

[guidance.json](guidance.json) 保存中英措辞与适用条件。[corrections.json](corrections.json) 每项都写明停止什么、改做什么。[library.json](library.json) 保存范文、对照练习和方法卡。目的或对象的标签为空，表示这一项不限，仍受协作方式约束。方法卡的链接供追读，提示和例子经过改写，也包含原创建议。

[practice.py](../connect/practice.py) 生成选取规则。网页可直接修改内嵌数据以外的部分。更新原始材料、提示词或规则后，在仓库根目录用 Node 24 和 Python 3.10+ 重新生成手册、网页和多语言目录。

```bash
node book/publish.mts
python -B web/build.py
python -B -m unittest discover -s tests
```

这些检查只验证组合工具和服务的行为。模型实际表现请用[对照任务](../evaluation/README.zh-CN.md)比较。
