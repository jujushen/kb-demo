from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTES_DIR = ROOT / "notes"
OUTPUT_DIR = ROOT / "output"
INDEX_FILE = OUTPUT_DIR / "index.md"

OUTPUT_DIR.mkdir(exist_ok=True)

note_files = sorted(NOTES_DIR.glob("*.md"))

lines = ["# Notes Index", ""]

if not note_files:
    lines.append("当前没有笔记。")
else:
    for file in note_files:
        title = file.stem
        first_line = ""
        try:
            text = file.read_text(encoding="utf-8")
            for line in text.splitlines():
                if line.strip():
                    first_line = line.strip()
                    break
        except Exception as e:
            first_line = f"读取失败: {e}"

        lines.append(f"- **{title}**: {first_line}")

INDEX_FILE.write_text("\n".join(lines), encoding="utf-8")
print(f"已生成: {INDEX_FILE}")