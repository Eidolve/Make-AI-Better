use make_ai_better::{compose, Language};

fn main() -> Result<(), String> {
    let (task, lang) = if std::env::args().any(|a| a == "--en") {
        ("Make editing a large image interactive.", Language::En)
    } else {
        ("让我能在大图上实时调色。", Language::ZhCn)
    };
    println!("{}", compose(task, "build", "software", "direct", &["25", "27", "37", "170", "172"], lang)?);
    Ok(())
}
