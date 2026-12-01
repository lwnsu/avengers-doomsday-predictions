#!/usr/bin/env python3
"""Lint the wiki: broken relative links, stray [[wikilinks]], orphan pages, missing frontmatter,
raw files without a source page.

Links must be relative markdown links (`[label](../entities/doctor-doom.md)`) so they render on GitHub.
Usage: python3 tools/lint.py            (run from the predictions/ root)
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
RAW = ROOT / "raw"
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
WIKILINK = re.compile(r"\[\[[^\]]+\]\]")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)  # links quoted in code are not links
SPECIAL = {"index", "log", "overview"}

pages = {p.resolve(): p for p in WIKI.rglob("*.md")}
stems = defaultdict(list)
for p in pages.values():
    stems[p.stem].append(p)
dupes = sorted(s for s, ps in stems.items() if len(ps) > 1)

inbound = defaultdict(set)
broken = defaultdict(set)
wikilinks = []
no_frontmatter = []
for path in pages.values():
    rel = path.relative_to(WIKI)
    text = path.read_text()
    if path.stem not in SPECIAL and not text.startswith("---\n"):
        no_frontmatter.append(str(rel))
    body = CODE.sub("", text)
    wikilinks += [f"{rel}: {w}" for w in WIKILINK.findall(body)]
    for target in MD_LINK.findall(body):
        if re.match(r"[a-z]+:", target) or target.startswith("#"):
            continue  # external URL or same-page anchor
        resolved = (path.parent / target.split("#", 1)[0]).resolve()
        if resolved.exists():
            if resolved != path.resolve():
                inbound[resolved].add(str(rel))
        else:
            broken[target].add(str(rel))

orphans = sorted(str(p.relative_to(WIKI)) for r, p in pages.items() if p.stem not in SPECIAL and not inbound[r])
raw_without_source = sorted(p.stem for p in RAW.rglob("*.md") if p.stem not in stems)

problems = 0
def report(title, items):
    global problems
    print(f"## {title}: {len(items)}")
    for item in items:
        print(f"  - {item}")
    problems += len(items)

report("duplicate slugs", dupes)
report("broken links", [f"{t} ← {', '.join(sorted(src))}" for t, src in sorted(broken.items())])
report("[[wikilinks]] (not rendered on GitHub)", wikilinks)
report("orphan pages (no inbound links)", orphans)
report("pages without frontmatter", no_frontmatter)
report("raw files without a source page", raw_without_source)
print(f"\n{len(pages)} pages, {sum(len(v) for v in inbound.values())} resolved link edges, {problems} problems")
sys.exit(1 if problems else 0)
