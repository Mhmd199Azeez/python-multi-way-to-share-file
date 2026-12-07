"""Build the card-game quiz pages: one self-contained HTML file per course.

Each course is a folder of lesson decks (*.json) that gets inlined into template.html.
"""
import json
import pathlib

root = pathlib.Path(__file__).parent

COURSES = [
    # (data folder, output file, page title, subject name, localStorage key)
    ("data", "index.html", "بطاقات الأحاديث النبوية التربوية", "الأحاديث النبوية التربوية", "hadithQuiz"),
    ("data-marriage", "marriage.html", "بطاقات إدارة الخلافات الزوجية", "إدارة الخلافات الزوجية", "marriageQuiz"),
    ("data-parenting", "parenting.html", "بطاقات تربية الأبناء", "تربية الأبناء", "parentingQuiz"),
    ("data-history", "history.html", "بطاقات التاريخ والسير", "التاريخ والسير", "historyQuiz"),
    ("data-tajweed", "tajweed.html", "بطاقات التجويد برواية حفص", "التجويد", "tajweedQuiz"),
]

template = (root / "template.html").read_text(encoding="utf-8")
for folder, out, title, subject, key in COURSES:
    lessons = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((root / folder).glob("*.json"))]
    html = (template.replace("/*DATA*/", json.dumps(lessons, ensure_ascii=False))
            .replace("{{TITLE}}", title).replace("{{SUBJECT}}", subject).replace("{{KEY}}", key))
    (root / out).write_text(html, encoding="utf-8")
    print(f"{out}: {len(lessons)} lessons, {sum(len(l['q']) for l in lessons)} questions")
