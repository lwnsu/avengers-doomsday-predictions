# Predictions wiki — schema

An LLM-maintained knowledge base in the style of Karpathy's
[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f):
raw sources go in, an interlinked markdown wiki is compiled from them, and
dated, scored predictions come out. Readable on GitHub and in Obsidian
(graph view, Dataview over frontmatter).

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

Slugs (filenames) are kebab-case and unique across the whole wiki. Source page
slug = raw filename stem (e.g. `sources/2026-11-23_final-trailer.md`).

**Links are relative markdown links, never `[[wikilinks]]`**, so they render on
GitHub as well as in Obsidian. The path is relative to the linking file:

- from `analyses/story-prediction.md` → `[Doctor Doom](../entities/doctor-doom.md)`
- from `index.md` → `[Doctor Doom](entities/doctor-doom.md)`
- link text: the page's short name ("Doctor Doom", "Stolen lives"); for a source
  citation, the slug words plus date: `[final trailer, 2026-11-23](../sources/2026-11-23_final-trailer.md)`
- escape `*` in link text (`Thunderbolts\*`).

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
- [Other page](../analyses/other-page.md)
```

- **Citations**: every non-obvious claim ends with one or more source links,
  e.g. `… appears with the Fantastic Four ([final trailer, 2026-11-23](../sources/2026-11-23_final-trailer.md)).`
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

- the page always shows the **current** forecast. Frontmatter has `as_of`
  (date of the current version), `first_forecast` and `revisions`;
- on revision, update the story and §4 values in place, and record the delta
  in a `## Changes` section: one dated subsection per revision listing only
  what changed (story bullets, scenario table, and `# | forecast | old | new |
  reason` rows; new items listed as "Added"). Never delete a Changes entry.
  Any earlier version must be rebuildable from §4 plus the Changes tables;
  git history is the backstop;
- each forecast is a numbered, falsifiable statement with a probability; never
  renumber. New items get the next free number;
- a `## Resolution` section is filled after release (hit/miss per item, Brier
  score for the current version and for each earlier version) and logged.

## Operations

**Ingest** (new source): save to `raw/`, create its `sources/` page
(metadata, 3–8 key takeaways, links to entities), update every affected
entity/concept/analysis page (typically 5–15), update `index.md`, append to
`log.md`. If the source changes a forecast, add a dated revision.

**Query**: read `index.md` first, then the relevant pages; answer with
citations. File durable answers back as `analyses/` pages.

**Lint**: run `python3 tools/lint.py` (broken links, stray `[[wikilinks]]`,
orphans, frontmatter, raw files without a source page), then look for
contradictions, stale claims (superseded by newer sources), claims without
citations, and entities mentioned often without a page. Log findings and fixes.
`python3 tools/build_index.py` regenerates the auto sections of `index.md`.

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
- **Reddit** blocks curl, the proxy and the in-app browser. Read it in a *visible*
  Chromium with a throwaway profile and a localhost-only CDP port, then drive it
  with `tools/cdp.mjs` (`status`, `nav <url>`, `text`, `eval <js>`); see
  `tools/reddit-feed.js` and `tools/reddit-thread.js`. Launch:
  `chromium --user-data-dir=<scratch>/reddit-profile --remote-debugging-address=127.0.0.1 --remote-debugging-port=9222 <url>`.
  Read only: no login, no voting or posting, no stealth patches. The user
  solves any CAPTCHA. Reddit's `.json` API returns 403 when logged out, so don't
  work around it; use the rendered pages. Close the browser when done.
