# Use Make AI Better in a program

[中文](README.zh-CN.md) · [Handbook](../book/methods.md) · [Python and MCP](../INTEGRATION.md)

The bundled [catalog.tsv](catalog.tsv) contains the passages and selection rules. Fetch one passage or combine several in a chosen order. This example brings together research in progress, the closest prior work and a surprising result.

```python
from connect.practice import passages
print(passages(["topic.9", "F04", 134], "en"))
```

### TypeScript

[Catalog](typescript/catalog.ts) accepts UTF-8 text from a file, browser asset or other host. It has no Python dependency. Put this example in `sdk/typescript/` or run `node sdk/typescript/demo.mts --en` with Node 24 from the repository root.

```ts
import { readFileSync } from "node:fs";
import { Catalog } from "./catalog.ts";

const book = new Catalog(readFileSync(new URL("../catalog.tsv", import.meta.url), "utf8"));
console.log(book.join(["topic.9", "F04", 134]));
console.log(book.get("prompt.17")); // Write a scene where a character has to choose
```

### Rust

The [local crate](rust/src/lib.rs) embeds the catalog at compile time and uses only the standard library. Keep the layout under `sdk/` intact. Set the path of the `make-ai-better` dependency in Cargo.toml to `sdk/rust`. Try `cargo run --offline --manifest-path sdk/rust/Cargo.toml --example demo -- --en`.

```rust
use make_ai_better::{join, Language};

fn main() -> Result<(), String> {
    let text = join(&["topic.9", "F04", "134"], Language::En)?;
    println!("{text}");
    Ok(())
}
```

### C and C++

The [C API](c/mab.h) and [C++ wrapper](cpp/mab.hpp) use the same Rust static library. Building the library requires Rust. The compiled program needs no Python, Node or background service. Run on Linux from the repository root with the default Cargo target directory.

```sh
cargo build --offline --manifest-path sdk/rust/Cargo.toml
lib=sdk/rust/target/debug/libmake_ai_better.a
cc -std=c11 sdk/c/demo.c "$lib" -ldl -lpthread -lm -o /tmp/mab-c
c++ -std=c++17 sdk/cpp/demo.cpp "$lib" -ldl -lpthread -lm -o /tmp/mab-cpp
/tmp/mab-c --en
/tmp/mab-cpp --en
```

```c
#include "mab.h"
#include <stdio.h>

int main(void) {
    char *text = mab_join("topic.9,F04,134", "en");
    if (!text) return 1;
    puts(text);
    mab_free(text);
    return 0;
}
```

In C++, `mab::join("topic.9,F04,134")` returns a `std::string`. C strings must be NUL-terminated UTF-8. C reports invalid input with `NULL`. C++ handles ownership and throws `std::invalid_argument`.

## Keys

| Key | Content |
|---|---|
| `1` … `180`, `example.37` | Named method with instruction, or the separate example |
| `topic.1` … `topic.30`, `story.1` … `story.12` | Chapter openings or prompts from the [worked examples](../book/judgment.md) |
| `prompt.1` … `prompt.24`, `variant.1` | Full prompts including the empirical alternative to #7 |
| `quick.1` … `quick.24`, `F01` … `F24` | [Short prompts and fixes](../book/quick.md) |
| `field.1` … `field.19`, `move.1` … `move.48` | [Field prompts](../prompts/fieldwork.md) and [practical moves](../references/moves.md) in reading order |
| `pair.scene.A`, `pair.scene.B`, etc. | Both requests for each of [15 pairs](../evaluation/cases.json), keyed by case ID. Review notes stay with the evaluator. |

## Free selection and task-specific composition

`join` keeps your selection and order. `compose` applies the handbook's rules for the goal, subject and role. All four examples demonstrate composition. [TypeScript](typescript/demo.mts) · [Rust](rust/examples/demo.rs) · [C](c/demo.c) · [C++](cpp/demo.cpp)

```ts
book.compose({
  task: "My proof is missing its last step.",
  aim: "discover", object: "formal", mode: "direct",
  select: ["gap", 7, 51], language: "en"
});
```

See [guidance.json](../practice/guidance.json) for keys. Select an emphasis, correction or method ID. Composition deduplicates selections and applies catalog order. Native clients report an error on incompatible selections, such as method 93 for a proof. Python `frame` and the web composer also offer automatic suggestions and report omissions separately. Manual assembly leaves the choice to you.

After editing content, [rebuild the catalog](../practice/README.md#editing) and recompile your Rust, C and C++ programs.
