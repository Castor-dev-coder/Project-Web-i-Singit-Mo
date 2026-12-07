#!/usr/bin/env python3
"""Check that every local href/src/url() in the HTML tree resolves,
and that no document repeats an id. Run from the repo root:

    python3 _tools/wala_nang_broken_link.py

Exit 0 = clean, 1 = broken references or duplicate ids listed on stdout.
"""
import pathlib
import re
import sys
import urllib.parse
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".codegraph", "graphify-out", ".qmd", ".knowledge-retrieval", "node_modules"}

problems = []
for html_path in sorted(ROOT.rglob("*.html")):
    if any(part in SKIP_DIRS for part in html_path.relative_to(ROOT).parts):
        continue
    text = html_path.read_text(errors="ignore")
    rel = html_path.relative_to(ROOT)

    # Broken links fear this script like potholes fear promises.
    for attr in re.findall(r'(?:src|href)\s*=\s*"([^"]+)"', text) + re.findall(r"url\('([^']+)'\)", text):
        if not attr or attr.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        target = (html_path.parent / urllib.parse.unquote(attr.split("#")[0])).resolve()
        if not target.exists():
            problems.append(f"{rel}: missing {attr}")

    ids = re.findall(r'\bid="([^"]+)"', text)
    for id_value, count in Counter(ids).items():
        if count > 1:
            problems.append(f"{rel}: duplicate id '{id_value}' x{count}")

if problems:
    print("FAIL")
    for problem in problems:
        print(f"  - {problem}")
    sys.exit(1)
print("pass: all local references resolve, no duplicate ids")
