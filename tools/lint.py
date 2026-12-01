#!/usr/bin/env python3
"""Lint the wiki: unresolved [[links]], orphan pages, missing frontmatter, raw files without a source page.

Usage: python3 tools/lint.py            (run from the predictions/ root)
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
RAW = ROOT / "raw"
LINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)  # links quoted in code are not links
SPECIAL = {"index", "log", "overview"}

pages = {p.stem: p for p in WIKI.rglob("*.md")}
dupes = [s for s in pages if len(list(WIKI.rglob(f"{s}.md"))) > 1]

inbound = defaultdict(set)
unresolved = defaultdict(set)
no_frontmatter = []
for slug, path in pages.items():
    text = path.read_text()
    if slug not in SPECIAL and not text.startswith("---\n"):
        no_frontmatter.append(slug)
    for target in LINK.findall(CODE.sub("", text)):
        target = target.strip()
        if target in pages:
            if target != slug:
                inbound[target].add(slug)
        else:
            unresolved[target].add(slug)

orphans = sorted(s for s in pages if s not in SPECIAL and not inbound[s])
raw_without_source = sorted(
    p.stem for p in RAW.rglob("*.md") if p.stem not in pages
)

problems = 0
def report(title, items):
    global problems
    print(f"## {title}: {len(items)}")
    for item in items:
        print(f"  - {item}")
    problems += len(items)

report("duplicate slugs", dupes)
report("unresolved links", [f"[[{t}]] ← {', '.join(sorted(src))}" for t, src in sorted(unresolved.items())])
report("orphan pages (no inbound links)", orphans)
report("pages without frontmatter", no_frontmatter)
report("raw files without a source page", raw_without_source)
print(f"\n{len(pages)} pages, {sum(len(v) for v in inbound.values())} resolved link edges, {problems} problems")
sys.exit(1 if problems else 0)
