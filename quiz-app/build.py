"""Build index.html: inlines every data/*.json lesson deck into template.html."""
import json
import pathlib

root = pathlib.Path(__file__).parent
lessons = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((root / "data").glob("*.json"))]
html = (root / "template.html").read_text(encoding="utf-8")
html = html.replace("/*DATA*/", json.dumps(lessons, ensure_ascii=False))
(root / "index.html").write_text(html, encoding="utf-8")
print(f"index.html built: {len(lessons)} lessons, {sum(len(l['q']) for l in lessons)} questions")
