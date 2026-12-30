// Run with Node 24. All paths are relative to this file.
import { readFileSync, writeFileSync } from "node:fs";

type Lang = "zh" | "en";
type Pair<T = string> = Record<Lang, T>;
type Named = { title: string, name: string };
type Prompt<T = string> = Named & Pair<T> & { when: string, example: string, more: number[] };
type Method = Named & Pair & { id: number, sample: string, sample_en: string, url: string };
type Topic = Named & Pair & { question: Pair, cards: number[], more: number[], prompt: number };
type Exercise = Named & { base: string, a: string, b: string, answer: string, intro: string, aen: string, ben: string, answer_en: string };
type Fix = { id: string, title: Pair, stop: Pair, do: Pair };

const read = (name: string) => JSON.parse(readFileSync(new URL("../practice/"+name+".json", import.meta.url), "utf8"));
const lib: { methods: Method[], topics: Topic[], prompts: Prompt<string[]>[], variations: Prompt<string[]>[], quick: Prompt[], cases: Exercise[] } = read("library");
const fixes: Fix[] = read("corrections");
const methods = new Map(lib.methods.map(m => [m.id, m]));
const anchor = (id: string) => '<a id="'+id+'"></a>';
const link = (name: string, path: string) => "["+name+"]("+path+")";
const code = (body: string) => "```text\n"+body+"\n```";
const num = (n: number) => String(n).padStart(2,"0");

function publish(lang: Lang) {
  const zh = lang === "zh";
  const title = (v: Named) => zh ? v.title : v.name;
  const file = (stem: string, cn = zh) => stem + (cn ? ".zh-CN" : "") + ".md";
  const book = (stem: string, label: string) => link(label, file(stem));
  const pages = [
    ["methods", zh ? "方法" : "Methods"], ["prompts", zh ? "完整提示词" : "Full prompts"],
    ["quick", zh ? "短句与纠偏" : "Short prompts and fixes"], ["pairs", zh ? "对照练习" : "Exercises"]
  ];
  function write(stem: string, name: string, lines: string[]) {
    const nav = [link(zh?"English":"中文",file(stem,!zh)),book("../README",zh?"首页":"Home"),
      ...pages.filter(([k])=>k!==stem).map(([k,v])=>book(k,v))].join(" · ");
    const text = ["# "+name,nav,...lines].join("\n\n")+"\n";
    writeFileSync(new URL(file(stem),import.meta.url),text);
  }
  const links = (ids: number[], local = false) => ids.map(id=>{
    const item = methods.get(id);
    if (!item) throw Error("Unknown method "+id);
    return link(title(item),(local?"":file("methods"))+"#m"+id);
  }).join(" · ");
  const prompt = (id: number) => link(title(lib.prompts[id-1]),file("prompts")+"#p"+id);
  const toc = (entries: Named[], prefix: string) => entries.map((it,i)=>link(num(i+1)+" "+title(it),"#"+prefix+(i+1))).join("　·　");
  const question = (t: Topic) => t.question[lang];
  const chapters = [
    zh?"每章从一个问题开始。可以整段复制，也可以顺着例子选方法。方法编号沿用《善用 AI》。":"Each chapter opens with a question and a prompt. The examples show when to use each method. Method numbers match the original handbook.",
    (zh?"| 章节 | 从这个问题开始 | 方法 |":"| Chapter | Starting question | Methods |")+"\n|---|---|---|\n"+
    lib.topics.map((t,i)=>"| "+link(num(i+1)+" "+title(t),"#t"+(i+1))+" | "+question(t)+" | "+t.cards[0]+"–"+t.cards.at(-1)+" |").join("\n")
  ];
  lib.topics.forEach((t,i)=>{
    chapters.push(anchor("t"+(i+1)), "## "+num(i+1)+"　"+title(t), "**"+question(t)+"**", code(t[lang]));
    for (const id of t.cards) {
      const m = methods.get(id)!;
      const source = m.url ? "　"+link(zh?"延伸阅读":"Reading",m.url) : "";
      chapters.push(anchor("m"+id),"### "+num(id)+"　"+title(m),m[lang],"> "+(zh?m.sample:m.sample_en)+source);
    }
    chapters.push([prompt(t.prompt),links(t.more,true),link(zh?"目录":"Contents","#contents")].join(" · "));
  });
  chapters.splice(1,0,anchor("contents"));
  write("methods",zh?"善用 AI · 30 个问题，180 种方法":"Make AI Better · 30 questions, 180 methods",chapters);
  function add<T extends string|string[]>(xs:string[], p: Prompt<T>,id:string,label:string) {
    const item = p[lang];
    xs.push(anchor(id),"## "+label+title(p),"> "+(zh?p.when:p.example),code(Array.isArray(item)?item.join("\n\n"):item),links(p.more));
  }
  const long = [zh?"引文是一种可能的处境。把框里的文字和你的原件一起发给 AI。每组末尾可以接着读相关方法。":"The quote sets the scene. Send the prompt with your own material. Follow the links after each prompt to explore the methods.",toc(lib.prompts,"p")];
  lib.prompts.forEach((p,i)=>{
    add(long,p,"p"+(i+1),num(i+1)+"　");
    if (i===6) for (const [j,v] of lib.variations.entries()) add(long,v,"v"+(j+1),zh?"07 实证篇　":"07 Empirical work · ");
  });
  write("prompts",zh?"善用 AI · 24 组完整提示词":"Make AI Better · 24 full prompts",long);
  const short = [link(zh?"工作已经跑偏？跳到 24 个纠偏例子":"Already off track? Jump to 24 course corrections","#fixes"),toc(lib.quick,"q")];
  lib.quick.forEach((p,i)=>add(short,p,"q"+(i+1),num(i+1)+"　"));
  short.push(anchor("fixes"),"## "+(zh?"中途纠偏":"Course corrections"), fixes.map(f=>link(f.title[lang],"#"+f.id)).join(" · "));
  for (const f of fixes) short.push(anchor(f.id),"### "+f.id+"　"+f.title[lang],code(f.stop[lang]+" "+f.do[lang]));
  write("quick",zh?"善用 AI · 24 条短提示与 24 种纠偏":"Make AI Better · 24 short prompts and 24 course corrections",short);
  const pairs = [zh?"每组共用同一份材料。只换一个问题，AI 的回答或行动应该变在哪里？":"Keep the material fixed and ask the two questions separately. What should change in the answer or action?",toc(lib.cases,"c")];
  lib.cases.forEach((c,i)=>{
    pairs.push(anchor("c"+(i+1)),"## "+num(i+1)+"　"+title(c),zh?c.base:c.intro,
      "- **A**　"+(zh?c.a:c.aen)+"\n- **B**　"+(zh?c.b:c.ben),
      "<details><summary>"+(zh?"看看区别":"Compare answers")+"</summary>\n\n"+(zh?c.answer:c.answer_en)+"\n\n</details>");
  });
  write("pairs",zh?"善用 AI · 同一份材料，两种问法":"Make AI Better · Same material, different questions",pairs);
}
publish("en");
publish("zh");
