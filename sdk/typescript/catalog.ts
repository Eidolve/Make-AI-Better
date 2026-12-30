export type Language = "en" | "zh-CN";
export type Task = {
  task: string;
  aim: string;
  object: string;
  mode: string;
  select?: readonly (number | string)[];
  language?: Language;
};
type Plan = { head: string[], additions: string[], end: string };
const keys = (field: string) => field ? field.split(",") : [];

/** Pass in the bundled UTF-8 catalog, using your host's file or asset loader. */
export class Catalog {
  private entries = new Map<string, Record<Language, string>>();
  private plans = new Map<string, Plan>();

  constructor(source: string) {
    for (const row of source.split(/\r?\n/)) {
      if (!row) continue;
      const [id, a, b, end] = row.split("\t");
      if (id.startsWith("@")) {
        this.plans.set(id.slice(1), {head: keys(a), additions: keys(b), end});
      } else {
        this.entries.set(id, {en: a.replaceAll("\\n", "\n"), "zh-CN": b.replaceAll("\\n", "\n")});
      }
    }
  }

  get(id: number | string, language: Language = "en"): string {
    const value = this.entries.get(String(id))?.[language];
    if (value === undefined) throw new RangeError("Unknown entry or language: "+id+" / "+language);
    return value;
  }

  /** Free selection keeps the caller's order, including intentional repeats. */
  join(ids: readonly (number | string)[], language: Language = "en"): string {
    return ids.map(id => this.get(id, language)).join("\n\n");
  }

  /** Explicit selection uses the same subject and role restrictions as the web composer. */
  compose({task, aim, object, mode, select = [], language = "en"}: Task): string {
    const path = [aim, object, mode].join("/");
    const plan = this.plans.get(path);
    if (!plan) throw new RangeError("Unknown combination: "+path);
    const pending = new Set(select.map(String));
    const ids = [...plan.head];
    for (const item of plan.additions) {
      const [key, target = key] = item.split("=");
      if (pending.delete(key)) ids.push(target);
    }
    if (pending.size) throw new RangeError("Unavailable in "+path+": "+[...pending].join(", "));
    ids.push(plan.end);
    return [task.trim(), this.join(ids, language)].filter(Boolean).join("\n\n");
  }
}
