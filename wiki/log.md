# Log

Append-only. Newest at the bottom. Format: `## [YYYY-MM-DD] operation | description`.

## [2026-11-23] schema | Created predictions wiki
- Wrote `CLAUDE.md` (layers, page format, evidence grades, prediction scoring, operations).
- Created `wiki/` skeleton: topics, sources, entities, concepts, analyses.

## [2026-11-23] ingest | Avengers: Doomsday — official marketing (21 raw)
- Day of the final trailer. Captured every teaser, trailer, synopsis, panel, poster, rating, runtime and Empire exclusive into `raw/avengers-doomsday/official/`.
- Source pages written for all 21. Built [Marketing timeline](analyses/marketing-timeline.md) and [Trailer dialogue](analyses/trailer-dialogue.md).
- Key takeaways: Doom "lost a child" (Joe Russo); "stolen lives… give them back"; Steve's "consequences" line; "To me, my X-Men!".

## [2026-11-23] ingest | Avengers: Doomsday — production, set photos, cast (40 raw)
- `raw/avengers-doomsday/production/`. Built [Production timeline](analyses/production-timeline.md), [Set photo catalog](analyses/set-photo-catalog.md), [Cast ledger](analyses/cast-ledger.md).
- Notable: the script wasn't locked at wrap, so the third act was likely settled in 2026 reshoots. Patrick Stewart died 2026-10-28 (his final role). Steinfeld confirmed as Kate Bishop 2026-11-22.

## [2026-11-23] ingest | Avengers: Doomsday — MCU lead-ins and comics (27 raw)
- `raw/avengers-doomsday/context/`. Built the concept pages ([Incursions](concepts/incursions.md), [Multiverse Earths](concepts/multiverse-earths.md), [Battleworld](concepts/battleworld.md), [Time Runs Out](concepts/time-runs-out.md), [Secret Wars (2015)](concepts/secret-wars-2015.md), [Secret Wars (1984)](concepts/secret-wars-1984.md), [Doom in the comics](concepts/doom-comics-history.md), [The Children's Crusade](concepts/childrens-crusade.md)) and the lead-in work pages.
- Notable: the *Endgame: Encore* bridge scenes (Sep 2026) and the *VisionQuest* tag (Nov 2026) show Doom collecting Banner and Wanda.

## [2026-11-23] ingest | Avengers: Doomsday — fan and analyst theories (28 raw)
- `raw/avengers-doomsday/theories/`. Renamed one raw file to `2026-11-12_empire-doom-worth-being-scared-of-theories.md` because its stem clashed with a context file (done before ingest).
- Built [Theory ranking](analyses/theory-ranking.md), with five of the wiki's own theories.

## [2026-11-23] ingest | Avengers: Doomsday — leaks and rumors (29 raw)
- `raw/avengers-doomsday/leaks/`. Built [Leak digest](analyses/leak-digest.md) and [Leaker reliability](analyses/leaker-reliability.md), plus `leaker-*` entity pages.
- The u/dborn1 outline (2026-02-27) is the core skeleton: its distinctive beats were later confirmed by official material (Loki at the Rogers house, the son, Mjolnir, the stolen-lives motive).

## [2026-11-23] predict | Avengers: Doomsday
- Wrote [Story prediction](analyses/story-prediction.md): one-paragraph answer, beat-by-beat plot with confidence tags, four ending scenarios (A: Doom wins plus Battleworld 50%, B 20%, C 20%, D 10%), 48 scorable forecasts.
- Companion pages: [Character fates](analyses/character-fates.md), [Cameo watch](analyses/cameo-watch.md), [Open questions](analyses/open-questions.md), [Doom's Tony Stark face](concepts/doom-tony-face.md), [Stolen lives](concepts/stolen-lives.md).
- Resolve after 2026-12-18 in the §6 Resolution section.

## [2026-11-23] lint | Full wiki, first pass
- Added `tools/lint.py` (unresolved links, orphans, frontmatter, raw files without a source page) and `tools/build_index.py` (the auto sections of [Index](index.md)).
- Fixed a malformed `[[[visionquest]]` link in [Trailer dialogue](analyses/trailer-dialogue.md).
- Corrections from the leaks pass: the Aug 2026 "Tony is Doom's son" leak's "stolen lives" wording is not independent (the line played at SDCC on Jul 25); Murphy's witch list (Death, Ancient One, Clea) is partly contradicted by the official witch colors ([Leak digest](analyses/leak-digest.md), [Latverian witches](entities/latverian-witches.md)).
- Downgraded the dborn1 claim "Steve's presence caused the incursion that killed Doom's family" from VALIDATED to SUPPORTED, because the causal link is not shown officially ([u/dborn1](entities/leaker-dborn1.md)).
- Result: 230 pages, 0 unresolved links, 0 orphans, all 145 raw files have source pages.

## [2026-12-01] schema | Wikilinks → relative markdown links (GitHub rendering)
- GitHub doesn't render `[[wikilinks]]`. Converted all 3,357 links in 230 wiki pages to relative markdown links (`[Doctor Doom](../entities/doctor-doom.md)`). Obsidian still resolves them.
- Link text: short page names for entities, concepts and analyses; "slug words, date" for source citations. The one alias was kept. Links inside code spans were left as-is.
- Earlier log entries were converted too. This changes link syntax only, not content, so the log stays append-only in substance. Raw files had no wikilinks and are untouched.
- `CLAUDE.md` documents the new link rule. `tools/lint.py` now checks relative paths and flags stray `[[wikilinks]]`. `tools/build_index.py` emits markdown links with escaped titles.
- Verified with a CommonMark renderer (tables enabled): all 3,357 internal links render as anchors. Lint: 0 problems.
