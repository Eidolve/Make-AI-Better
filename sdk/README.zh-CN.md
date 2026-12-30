# 在自己的程序里用《善用 AI》

[English](README.md) · [手册](../book/methods.zh-CN.md) · [Python 和 MCP](../INTEGRATION.zh-CN.md)

内容和组合规则都在仓库随附的 [catalog.tsv](catalog.tsv) 中。可以直接取一段，也可以按自己的次序组合。下面的例子把研究中途的判断、先例比较和意外发现放在一起。

```python
from connect.practice import passages
print(passages(["topic.9", "F04", 134], "zh-CN"))
```

### TypeScript

[Catalog](typescript/catalog.ts) 接收 UTF-8 字符串，既能在 Node 中读文件，也能在浏览器或其他宿主中加载文本资源。不依赖 Python。把下列代码保存在 `sdk/typescript/` 下，或在仓库根目录用 Node 24 运行 `node sdk/typescript/demo.mts`。

```ts
import { readFileSync } from "node:fs";
import { Catalog } from "./catalog.ts";

const book = new Catalog(readFileSync(new URL("../catalog.tsv", import.meta.url), "utf8"));
console.log(book.join(["topic.9", "F04", 134], "zh-CN"));
console.log(book.get("prompt.17", "zh-CN")); // 写一个人物必须作出选择的场景
```

### Rust

[本地 crate](rust/src/lib.rs) 编译时嵌入目录，无第三方依赖。保留 `sdk/` 内部的相对路径。在项目的 Cargo.toml 中把 `make-ai-better` 的 `path` 指向 `sdk/rust`。可运行 `cargo run --offline --manifest-path sdk/rust/Cargo.toml --example demo`。

```rust
use make_ai_better::{join, Language};

fn main() -> Result<(), String> {
    let text = join(&["topic.9", "F04", "134"], Language::ZhCn)?;
    println!("{text}");
    Ok(())
}
```

### C 和 C++

[C 接口](c/mab.h)和 [C++ 封装](cpp/mab.hpp)共用 Rust 静态库。构建静态库需要 Rust，使用编译好的程序无需 Python、Node 或单独启动服务。下列命令在 Linux 仓库根目录执行，使用 Cargo 默认输出目录。

```sh
cargo build --offline --manifest-path sdk/rust/Cargo.toml
lib=sdk/rust/target/debug/libmake_ai_better.a
cc -std=c11 sdk/c/demo.c "$lib" -ldl -lpthread -lm -o /tmp/mab-c
c++ -std=c++17 sdk/cpp/demo.cpp "$lib" -ldl -lpthread -lm -o /tmp/mab-cpp
/tmp/mab-c
/tmp/mab-cpp --en
```

```c
#include "mab.h"
#include <stdio.h>

int main(void) {
    char *text = mab_join("topic.9,F04,134", "zh-CN");
    if (!text) return 1;
    puts(text);
    mab_free(text);
    return 0;
}
```

C++ 直接调用 `mab::join("topic.9,F04,134", "zh-CN")`，返回 `std::string`。C 接口使用以空字符结尾的 UTF-8 字符串，失败时返回 `NULL`。C++ 封装自动释放内存，输入有误时抛出 `std::invalid_argument`。

## 内容编号

| 键 | 内容 |
|---|---|
| `1` … `180`，`example.37` | 方法名和指令，或单独取一个例子 |
| `topic.1` … `topic.30`，`story.1` … `story.12` | 章首提示，或 [12 篇实例](../book/judgment.zh-CN.md)末尾的提示 |
| `prompt.1` … `prompt.24`，`variant.1` | 完整提示词，第 7 组另附实证篇 |
| `quick.1` … `quick.24`，`F01` … `F24` | [短提示与纠偏](../book/quick.zh-CN.md) |
| `field.1` … `field.19`，`move.1` … `move.48` | [任务提示词](../prompts/zh/fieldwork.md)与[具体做法](../zh/moves.md)，按正文次序 |
| `pair.scene.A`，`pair.scene.B` 等 | [15 组成对任务](../evaluation/cases.json)的题干，按 `pair.题名.A` 或 `.B` 取出。评阅说明留给评阅人 |

## 自由组合与按任务筛选

`join` 按指定顺序取任意段落。`compose` 用目标、对象和协作方式选择适用内容。四个原生示例都演示了后者。[TypeScript](typescript/demo.mts) · [Rust](rust/examples/demo.rs) · [C](c/demo.c) · [C++](cpp/demo.cpp)

```ts
book.compose({
  task: "我的证明只差最后一步。",
  aim: "discover", object: "formal", mode: "direct",
  select: ["gap", 7, 51], language: "zh-CN"
});
```

可选项见 [guidance.json](../practice/guidance.json)。`select` 可放加强项、纠偏编号和方法编号。显式选择会去重，按目录顺序组合。若把只适合实验的第 93 项塞进证明，原生接口会报错。Python `frame` 和网页支持自动建议，并把不适用项单独列出。手动组合不改写你的选择。

更新内容后按[维护说明](../practice/README.zh-CN.md#修改内容)重新生成目录。Rust、C、C++ 需要重新编译。
