#!/usr/bin/env python3
"""Regenerate the auto-maintained blocks of wiki/index.md (sources and leakers).

The hand-written part of index.md is left alone; only the text between
`<!-- auto:NAME:start -->` and `<!-- auto:NAME:end -->` markers is replaced.
Usage: python3 tools/build_index.py   (run from the predictions/ root)
"""
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
INDEX = WIKI / "index.md"


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith(" "):
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip().strip('"')
    return fm


def title(text, fallback):
    """H1 of the page, escaped for use as markdown link text."""
    m = re.search(r"^# (.+)$", text, re.M)
    raw = m.group(1).strip() if m else fallback
    return re.sub(r"(?<!\\)([*\[\]])", r"\\\1", raw)


def sources_block():
    groups = defaultdict(list)
    for p in sorted((WIKI / "sources").glob("*.md")):
        text = p.read_text()
        fm = frontmatter(text)
        raw = fm.get("raw", "")
        category = raw.split("/")[2] if raw.count("/") >= 3 else "other"
        groups[category].append(
            f"- [{title(text, p.stem)}](sources/{p.name}) · `{fm.get('grade', '?')}` · {fm.get('kind', '?')}"
        )
    order = ["official", "production", "context", "leaks", "theories", "other"]
    out = []
    for cat in order:
        if groups.get(cat):
            out.append(f"### {cat} ({len(groups[cat])})")
            out.extend(groups[cat])
            out.append("")
    return "\n".join(out).rstrip()


def leakers_block():
    rows = []
    for p in sorted((WIKI / "entities").glob("leaker-*.md")):
        text = p.read_text()
        fm = frontmatter(text)
        rows.append(f"- [{title(text, p.stem)}](entities/{p.name}) · reliability `{fm.get('reliability', '?')}`")
    return "\n".join(rows)


def replace_block(text, name, body):
    pattern = re.compile(rf"(<!-- auto:{name}:start -->\n)(?:.*?\n)?(<!-- auto:{name}:end -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"marker auto:{name} missing in index.md")
    return pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)


text = INDEX.read_text()
text = replace_block(text, "sources", sources_block())
text = replace_block(text, "leakers", leakers_block())
INDEX.write_text(text)
print("index.md regenerated")
