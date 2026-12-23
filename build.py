#!/usr/bin/env python3
"""Собирает index.html: подставляет src/data.js в src/template.html."""
from pathlib import Path

root = Path(__file__).parent
template = (root / "src" / "template.html").read_text(encoding="utf-8")
data = (root / "src" / "data.js").read_text(encoding="utf-8")
assert template.count("/*__DATA__*/") == 1
(root / "index.html").write_text(template.replace("/*__DATA__*/", data), encoding="utf-8")
print("index.html собран")
