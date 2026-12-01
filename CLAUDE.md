# Predictions wiki — schema

An LLM-maintained knowledge base in the style of Karpathy's
[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f):
raw sources go in, an interlinked markdown wiki is compiled from them, and
dated, scored predictions come out. Browse it in Obsidian (wikilinks, graph
view, Dataview over frontmatter).

## Layers

| Layer | Path | Owner | Rule |
|---|---|---|---|
| Raw sources | `raw/<topic>/<category>/` | collected by agents/human | **Immutable.** Never edit after capture; add a new file instead. |
| Wiki | `wiki/` | the LLM | Rewritten freely as evidence changes. Every claim cites a source page. |
| Schema | `CLAUDE.md` (this file) | human + LLM | Co-evolves; record changes in `wiki/log.md`. |

Raw files are extraction notes (facts, beats, short quotes under ~15 words),
not verbatim article copies. Filename: `<published-YYYY-MM-DD>_<slug>.md`,
with frontmatter `title, url, publisher, published, captured, kind`.

## Wiki layout

```
wiki/
  index.md        catalog of every page, one line each, by category — read first
  log.md          append-only operation history
  overview.md     one-screen synthesis of the whole wiki
  topics/         one hub page per prediction topic
  sources/        one page per raw file, same stem as the raw filename
  entities/       characters, people, films, teams, leakers
  concepts/       mythology, comic arcs, theories, recurring ideas
  analyses/       catalogs, comparisons, claim ledgers, predictions
```

Slugs are kebab-case and unique across the whole wiki, so `[[slug]]` resolves
without a folder. Source page slug = raw filename stem
(e.g. `[[2026-11-23_final-trailer-gma]]`).

## Page format

```markdown
---
type: topic | source | entity | concept | analysis
topic: avengers-doomsday          # list if shared across topics
tags: [character, villain]
updated: YYYY-MM-DD
sources: 7                        # number of source pages cited
---
# Title

One-paragraph summary.

## Sections…

## Related
- [[other-page]]
```

- **Citations**: every non-obvious claim ends with one or more source links,
  e.g. `… appears with the Fantastic Four ([[2026-11-23_final-trailer-gma]]).`
- **Evidence grade**, used on claims in entity/analysis pages:
  - `OFFICIAL` — shown/said in Marvel/Disney material or on record by the filmmakers
  - `CONFIRMED` — trade report (Deadline/THR/Variety) or photo/video evidence
  - `CREDIBLE` — leaker with a strong track record, or ≥2 independent leaks agree
  - `RUMOR` — single or weak source
  - `DEBUNKED` — contradicted by official material or a stronger source
  - `INFERENCE` — the LLM's own reasoning; always say what it rests on
- **Contradictions** stay visible: list both claims with sources under a
  `## Conflicts` heading rather than silently picking one.

## Predictions

Prediction pages live in `analyses/` and are written to be scored later:

- dated `as_of` in frontmatter; never edit a past forecast — supersede it
  with a new dated section or page and link the two;
- each forecast is a numbered, falsifiable statement with a probability;
- a `## Resolution` section is filled after release (hit/miss per item,
  Brier score) and logged.

## Operations

**Ingest** (new source): save to `raw/`, create its `sources/` page
(metadata, 3–8 key takeaways, links to entities), update every affected
entity/concept/analysis page (typically 5–15), update `index.md`, append to
`log.md`. If the source changes a forecast, add a dated revision.

**Query**: read `index.md` first, then the relevant pages; answer with
citations. File durable answers back as `analyses/` pages.

**Lint**: look for contradictions, stale claims (superseded by newer
sources), orphan pages, unresolved wikilinks, claims without citations, and
entities mentioned often without a page. Log findings and fixes.

## Log format

`wiki/log.md` is append-only; newest entries at the bottom; each entry starts:

```
## [YYYY-MM-DD] ingest | <what>
## [YYYY-MM-DD] query | <question>
## [YYYY-MM-DD] lint | <scope>
## [YYYY-MM-DD] predict | <topic>
## [YYYY-MM-DD] resolve | <topic>
```

## Research notes

- Search order when a page won't open: direct → SOCKS5 proxy
  `socks5h://earflap.fox-banana.ts.net:1080` (curl `--proxy`) → built-in browser.
- Don't paste whole articles; keep quotes short.
