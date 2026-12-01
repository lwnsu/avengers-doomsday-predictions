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

## [2026-12-01] ingest | Avengers: Doomsday — week after the final trailer (41 raw)
- **Official (18):** the international "kneel before Doom" teaser; the Magneto vs Doom "Extinction" spot (scarred face glimpsed); the Japanese "Choices" spot; the Turkish spot (Latveria, "Beloved Son — Malachi Von Doom" memorial); Japanese Sentinel and Steve+Thor spots; the ABC Holiday Spectacular (a parks segment, no confirmed new footage); the EW cover story; Feige on Secret Wars and Battleworld; the Stewart tributes; SFX/Joe Russo on the opening; the BND re-release bonus scene (cut from Doomsday); the global tour; box-office tracking; MPA rating verified on filmratings.com; the Sienna Spiro song.
- **Leaks, theories, markets (13):** ScreenCulture's cold open (backed by DanielRPK and MTTSH); the unattributed third-act text (Magneto-mask beat validated); bluemintues' fourth version; Cryptic's runtime and embargo; rumor noise (Boris cut, Cillian, Moon Knight); tie-ins (Monopoly GO! cannons validate dborn1 beat 6); Polymarket and Kalshi prices; six theory roundups.
- **Reddit, read live (7):** first direct read. A visible Chromium driven over CDP (`tools/cdp.mjs`) with a throwaway profile, read-only, no login, no CAPTCHA appeared. Captured the r/MarvelStudiosSpoilers feed (Nov 22 → Dec 1, 102 posts), the NopeNotHill, SukunaOnFN and Perez leak threads, the mask threads, and theory threads. **Verified the u/dborn1 comment live: unedited.**
- Updated: [Marketing timeline](analyses/marketing-timeline.md), [Trailer dialogue](analyses/trailer-dialogue.md), [Leak digest](analyses/leak-digest.md), [Leaker reliability](analyses/leaker-reliability.md), [Theory ranking](analyses/theory-ranking.md), [Character fates](analyses/character-fates.md), [Cameo watch](analyses/cameo-watch.md), [Open questions](analyses/open-questions.md), the hub, 12 entity/concept pages, and 8 leaker pages (dated "Update 2026-12-01" sections).

## [2026-12-01] predict | Avengers: Doomsday — revision 1
- Added [Story prediction §7](analyses/story-prediction.md#7-changes). The Nov 23 forecasts (§1–§4) are kept unchanged. *(Anchor updated 2026-12-02 after the page merge, see below.)*
- Big moves: #5 face shown 0.75→0.50; #11 cold-open incursion 0.60→0.80; #25 Xavier or Magneto dies 0.60→0.70; #36 Tobey 0.60→0.80; #37 Wolverine 0.65→0.82; #38 Deadpool 0.50→0.68; #3 loss tied to Steve 0.65→0.75; #1 Doom from 828 0.80→0.90.
- Scenarios: A 50% / B 30% / C 14% / D 6% (Doom ends on top 0.80).
- New forecasts #49–#54: Malachi named, Bucky dies, Xavier dies, Doom flashbacks, cannon plan, new Sue power.

## [2026-12-01] schema | Reddit research method
- `CLAUDE.md` research notes now describe the visible-Chromium + CDP route for Reddit, with its limits: read-only, no login, no stealth, the user solves any CAPTCHA, the logged-out `.json` 403 is respected. Added `tools/cdp.mjs`, `tools/reddit-feed.js`, `tools/reddit-thread.js`.

## [2026-12-02] schema | Story prediction merged into a single current forecast
- At the user's request, [Story prediction](analyses/story-prediction.md) now shows one current forecast (as of 2026-12-01) instead of the Nov 23 sections plus a separate revision. The Dec 1 story changes, scenarios and probabilities are merged into §1–§4. New items #49–#54 sit in their categories. Forecast #5's criterion is clarified in place.
- §7 is now **Changes**: a dated subsection per revision listing only what changed (37 changed forecasts with old → new and reason, scenario deltas, 6 added items).
- Verified by script: all 54 forecasts are present, and rebuilding from §4 plus §7 reproduces the Nov 23 forecast exactly (it also matches commit `853747f`).
- `CLAUDE.md` Predictions rules are updated to this convention (current forecast in place, deltas in Changes, never renumber, score every version). Links to the old `#7-revision-2026-12-01` anchor were updated in the overview, index, log and character-fates pages.
