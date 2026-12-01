# Predictions

An LLM-maintained prediction wiki following Karpathy's
[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern.

- **Start here:** `wiki/overview.md`, then `wiki/index.md`.
- **Current topic:** Avengers: Doomsday (resolves 2026-12-18). The prediction is in `wiki/analyses/story-prediction.md`.
- **Rules:** `CLAUDE.md` defines the schema, evidence grades and operations (ingest, query, lint, predict, resolve).
- **Tools:** `python3 tools/lint.py` checks links and coverage; `python3 tools/build_index.py` regenerates the auto sections of the index.

Links are relative markdown links, so pages render and link correctly on GitHub. Opening the folder as an
Obsidian vault also works (graph view, Dataview over frontmatter). If you edit in Obsidian, set
*Settings → Files and links → Use [[Wikilinks]]* off and *New link format* to *Relative path to file*.
