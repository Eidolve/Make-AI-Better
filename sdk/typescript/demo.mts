import {readFileSync} from "node:fs";
import {Catalog, type Language} from "./catalog.ts";

const catalog = new Catalog(readFileSync(new URL("../catalog.tsv", import.meta.url), "utf8"));
const language: Language = process.argv.includes("--en") ? "en" : "zh-CN";
const task = language === "en" ? "Make editing a large image interactive." : "让我能在大图上实时调色。";
console.log(catalog.compose({task, aim:"build", object:"software", mode:"direct",
  select:[25, 27, 37, 170, 172], language}));
