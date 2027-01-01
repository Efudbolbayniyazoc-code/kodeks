import json
from pathlib import Path

data = {
    "title": "Ministrler Kabineti",
    "section": "1-bo‘lim",
    "articles": [
        {"num": 1, "text": "1-modda / band matni...", "audio": None},
        {"num": 2, "text": "2-modda / band matni...", "audio": None},
    ],
}

p = Path("nizomlar.json")
items = json.loads(p.read_text(encoding="utf-8")) if p.exists() else []
if not isinstance(items, list):
    items = [items]
items.append(data)
p.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
print("OK: nizomlar.json yangilandi")
