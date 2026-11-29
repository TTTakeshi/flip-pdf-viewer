from pathlib import Path
import json

root = Path(__file__).resolve().parent
pdfs = sorted(
    (path.relative_to(root).as_posix() for path in root.rglob("*.pdf")),
    key=str.lower,
)

(root / "pdf-list.json").write_text(
    json.dumps(pdfs, ensure_ascii=False, indent=2),
    encoding="utf-8",
)
print(f"Generated pdf-list.json with {len(pdfs)} PDF(s)")
