# Log

Append-only. Newest at the bottom. Format: `## [YYYY-MM-DD] operation | description`.

## [2026-11-23] schema | Created predictions wiki
- Wrote `CLAUDE.md` (layers, page format, evidence grades, prediction scoring, operations).
- Created `wiki/` skeleton: topics, sources, entities, concepts, analyses.

## [2026-11-23] ingest | Avengers: Doomsday — official marketing (21 raw)
- Day of the final trailer. Captured every teaser, trailer, synopsis, panel, poster, rating, runtime and Empire exclusive into `raw/avengers-doomsday/official/`.
- Source pages written for all 21. Built [[marketing-timeline]] and [[trailer-dialogue]].
- Key takeaways: Doom "lost a child" (Joe Russo); "stolen lives… give them back"; Steve's "consequences" line; "To me, my X-Men!".

## [2026-11-23] ingest | Avengers: Doomsday — production, set photos, cast (40 raw)
- `raw/avengers-doomsday/production/`. Built [[production-timeline]], [[set-photo-catalog]], [[cast-ledger]].
- Notable: the script wasn't locked at wrap, so the third act was likely settled in 2026 reshoots. Patrick Stewart died 2026-10-28 (his final role). Steinfeld confirmed as Kate Bishop 2026-11-22.

## [2026-11-23] ingest | Avengers: Doomsday — MCU lead-ins and comics (27 raw)
- `raw/avengers-doomsday/context/`. Built the concept pages ([[incursions]], [[multiverse-earths]], [[battleworld]], [[time-runs-out]], [[secret-wars-2015]], [[secret-wars-1984]], [[doom-comics-history]], [[childrens-crusade]]) and the lead-in work pages.
- Notable: the *Endgame: Encore* bridge scenes (Sep 2026) and the *VisionQuest* tag (Nov 2026) show Doom collecting Banner and Wanda.

## [2026-11-23] ingest | Avengers: Doomsday — fan and analyst theories (28 raw)
- `raw/avengers-doomsday/theories/`. Renamed one raw file to `2026-11-12_empire-doom-worth-being-scared-of-theories.md` because its stem clashed with a context file (done before ingest).
- Built [[theory-ranking]], with five of the wiki's own theories.

## [2026-11-23] ingest | Avengers: Doomsday — leaks and rumors (29 raw)
- `raw/avengers-doomsday/leaks/`. Built [[leak-digest]] and [[leaker-reliability]], plus `leaker-*` entity pages.
- The u/dborn1 outline (2026-02-27) is the core skeleton: its distinctive beats were later confirmed by official material (Loki at the Rogers house, the son, Mjolnir, the stolen-lives motive).

## [2026-11-23] predict | Avengers: Doomsday
- Wrote [[story-prediction]]: one-paragraph answer, beat-by-beat plot with confidence tags, four ending scenarios (A: Doom wins plus Battleworld 50%, B 20%, C 20%, D 10%), 48 scorable forecasts.
- Companion pages: [[character-fates]], [[cameo-watch]], [[open-questions]], [[doom-tony-face]], [[stolen-lives]].
- Resolve after 2026-12-18 in the §6 Resolution section.

## [2026-11-23] lint | Full wiki, first pass
- Added `tools/lint.py` (unresolved links, orphans, frontmatter, raw files without a source page) and `tools/build_index.py` (the auto sections of [[index]]).
- Fixed a malformed `[[[visionquest]]` link in [[trailer-dialogue]].
- Corrections from the leaks pass: the Aug 2026 "Tony is Doom's son" leak's "stolen lives" wording is not independent (the line played at SDCC on Jul 25); Murphy's witch list (Death, Ancient One, Clea) is partly contradicted by the official witch colors ([[leak-digest]], [[latverian-witches]]).
- Downgraded the dborn1 claim "Steve's presence caused the incursion that killed Doom's family" from VALIDATED to SUPPORTED, because the causal link is not shown officially ([[leaker-dborn1]]).
- Result: 230 pages, 0 unresolved links, 0 orphans, all 145 raw files have source pages.
