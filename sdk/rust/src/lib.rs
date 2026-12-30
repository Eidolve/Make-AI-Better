//! In-process lookup and prompt composition. No files are read at runtime.
use std::collections::HashMap;
use std::sync::OnceLock;

mod ffi;

#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Language {
    En,
    ZhCn,
}

type Columns = (&'static str, &'static str, &'static str);

fn records() -> &'static HashMap<&'static str, Columns> {
    static TABLE: OnceLock<HashMap<&str, Columns>> = OnceLock::new();
    TABLE.get_or_init(|| {
        include_str!("../../catalog.tsv").lines().map(|line| {
            let mut fields = line.split('\t');
            let id = fields.next().unwrap();
            let a = fields.next().unwrap();
            let b = fields.next().unwrap();
            (id, (a, b, fields.next().unwrap_or_default()))
        }).collect()
    })
}

pub fn get(key: &str, lang: Language) -> Result<String, String> {
    let &(en, zh, _) = records().get(key).filter(|_| !key.starts_with('@'))
        .ok_or_else(|| format!("Unknown entry: {key}"))?;
    let body = match lang {Language::En => en, Language::ZhCn => zh};
    Ok(body.replace("\\n", "\n"))
}

/// Combine any passages in the caller's chosen order.
pub fn join(ids: &[&str], lang: Language) -> Result<String, String> {
    let parts: Result<Vec<_>, _> = ids.iter().map(|id| get(id, lang)).collect();
    Ok(parts?.join("\n\n"))
}

/// Explicit selection. Incompatible or unknown IDs return an error.
pub fn compose(task: &str, aim: &str, object: &str, mode: &str,
               selected: &[&str], lang: Language) -> Result<String, String> {
    let path = format!("@{aim}/{object}/{mode}");
    let &(head, options, end) = records().get(path.as_str())
        .ok_or_else(|| format!("Unknown combination: {path}"))?;
    let mut pending = selected.to_vec();
    let mut keys: Vec<_> = head.split(',').filter(|s| !s.is_empty()).collect();
    for option in options.split(',').filter(|s| !s.is_empty()) {
        let (key, target) = option.split_once('=').unwrap_or((option, option));
        if pending.contains(&key) {
            keys.push(target);
            pending.retain(|x| *x != key);
        }
    }
    if !pending.is_empty() {
        return Err(format!("Unavailable in {path}: {}", pending.join(", ")));
    }
    keys.push(end);
    let body = join(&keys, lang)?;
    let task = task.trim();
    if task.is_empty() { Ok(body) } else { Ok(format!("{task}\n\n{body}")) }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn role_and_subject() {
        assert!(get("37", Language::ZhCn).unwrap().contains("阿姆达尔"));
        assert!(join(&["topic.9", "F04"], Language::En).unwrap().contains("\n\n"));
        assert!(compose("", "discover", "formal", "direct", &["93"], Language::En).is_err());
        let s = compose("Try", "learn", "formal", "coach", &[], Language::En).unwrap();
        assert!(s.contains("wait for my"));
    }
}
