# 善用 AI

[English](README.md)　[在线阅读](book/judgment.zh-CN.md)　[下载离线版](https://github.com/Eidolve/Make-AI-Better/raw/refs/heads/main/web/index.html)　[接入 Agent](INTEGRATION.zh-CN.md)

**如果把眼前这一步做到极致，原来的问题还剩多少？**

有人请 AI 把一个求解器加速 100 倍。一次运行 100 秒，求解占 80 秒，读入和准备占 20 秒。哪怕求解只用一瞬间，全程也只能快到 5 倍。

再问一句，「每次都要重新读入吗？」如果设计师在同一幅图上反复改动一处，最值得发明的，可能是只重算受影响部分的办法。

这本手册收集科学家、工程师、教师、作者和设计者解决问题的方法。你可以读例子，沿着问题找方法，或把写好的提示词连同手头的材料发给 AI。

## 从你手上的事开始

| 你遇到的情形 | 值得一读 | 直接发给 AI |
|---|---|---|
| 还不太说得清自己要什么 | [怎样开口](START.zh-CN.md) · [用初稿发现需求](book/methods.zh-CN.md#m66) | [先做出一小段](book/methods.zh-CN.md#t11) |
| 选题很多，拿不准哪个值得几年投入 | [汉明之问](book/methods.zh-CN.md#m1) · [机会成本](book/methods.zh-CN.md#m3) | [选择研究主线](book/prompts.zh-CN.md#p5) |
| 一篇论文看起来已经做过了 | [先查等价，再谈原创](book/methods.zh-CN.md#m50) | [辨清先例与真正空白](book/prompts.zh-CN.md#p6) |
| 方法有效，解释却出了问题 | [强推断](book/methods.zh-CN.md#m13) · [用长尾寻找机会](book/methods.zh-CN.md#m172) | [补推导](book/prompts.zh-CN.md#p7) · [查实证](book/prompts.zh-CN.md#v1) |
| 系统越改越难维护 | [高内聚、低耦合、深模块](book/judgment.zh-CN.md#高内聚低耦合深模块) | [系统设计与协作](book/prompts.zh-CN.md#p11) |
| 局部性能很好，全程依旧太慢 | [阿姆达尔定律](book/methods.zh-CN.md#m37) · [从极限倒推](book/methods.zh-CN.md#m170) | [数量级的提速](book/prompts.zh-CN.md#p12) |
| 样件能做成，换一班人就不行 | [把熟手的判断教给系统](book/judgment.zh-CN.md#把熟手的判断教给系统) | [实验平台](book/prompts.zh-CN.md#p9) · [制造](book/prompts.zh-CN.md#p14) |
| 写的每句话都对，读起来却很平 | [一句对白留多少](book/judgment.zh-CN.md#一句对白留多少) · [借鉴好作品](book/methods.zh-CN.md#t30) | [创作](book/prompts.zh-CN.md#p17) · [设计](book/prompts.zh-CN.md#p18) |
| 当时听懂了，换道题又不会 | [让学生有机会犯一个有用的错](book/judgment.zh-CN.md#让学生有机会犯一个有用的错) | [讲清原理](book/prompts.zh-CN.md#p19) · [独立练习](book/prompts.zh-CN.md#p20) |
| 该怎样选择、协作或帮助别人 | [选择何时翻转](book/methods.zh-CN.md#t13) · [谁仍然做不成](book/methods.zh-CN.md#t24) | [决策](book/prompts.zh-CN.md#p15) · [协作](book/prompts.zh-CN.md#p16) · [照料](book/prompts.zh-CN.md#p22) · [体验](book/prompts.zh-CN.md#p24) |

## 把一件做偏了的事接着做下去

```text
先回到我的原话、后来明确的修改和实际做出的成果。哪一步把暂定的做法当成了最终目标？哪条结论靠的是反复转述的猜测？保留独立成立的发现，拿掉已经失效的限制。

假如当前方案完全成功，最难的部分还剩多少？如果已有成果比原先设想的更有价值，拿最好的现有工作来比，指出它多解释了什么、让谁第一次能做什么。禁止拿旧路线已经暴露的困难和新路线想象中的优势比较。

从可靠结果往前推，从目标往回找。找出两头接不上的具体一步。若几个方案都卡在这里，检查它们共用了哪个未经证实的前提。换一种表示、构造或工作方式，亲手把缺的那一步做出来，用结果决定接下来往哪里走。

不降低目标，不挑有利样例，不因一次成败或我的语气改口。能做的现在就做，别停在复盘和计划上。
```

## 整本手册

[12 篇实例](book/judgment.zh-CN.md)　[30 个问题与 180 种方法](book/methods.zh-CN.md)　[24 组完整提示词](book/prompts.zh-CN.md)　[短提示与中途纠偏](book/quick.zh-CN.md)　[12 组对照练习](book/pairs.zh-CN.md)

[通用提示词](prompts/zh/system-prompt.md)　[按任务深入](prompts/zh/fieldwork.md)　[48 种具体做法](zh/moves.md)　[分领域指南](zh/core.md)

下载 [web/index.html](https://github.com/Eidolve/Make-AI-Better/raw/refs/heads/main/web/index.html)，用浏览器打开。可以让工具推荐，也可以在「手册与方法」里跨章选段、调换顺序、一次复制。输入留在本页。

## 用在产品和研究里

- [技能与 MCP](INTEGRATION.zh-CN.md)　把原则、领域经验和当前任务分别放在助手能用到它们的地方。
- [Python](practice/README.zh-CN.md) · [TypeScript、Rust、C、C++](sdk/README.zh-CN.md)　直接取用中英文内容，自由组合或按任务筛选。
- [行为对照实验](evaluation/README.zh-CN.md)　改变一个该影响决定的事实，再单独改变无关措辞。观察系统的动作和最后的结果。

[人机协作](https://github.com/Eidolve/Human-AI-Collaboration) · [模型可解释性实验室](https://github.com/Eidolve/Model-Interpretability-Lab) · [MIT 许可](LICENSE)
