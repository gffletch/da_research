# sweep_tools

Scripts for a corpus sweep, saved after the 30 Nov 2026 sweep so the next one
does not rebuild them. They encode the fixes for the problems that sweep hit;
the full log is in the session memory `da-research-sweep-pitfalls`, the method
rules in `CLAUDE.md`.

**Conventions.** Run from the repo root. `WORK` is a scratch directory outside
the repo; all downloads go to `WORK/dl/`. Never put downloads inside
`sweep_tools/` (scripts import `dtlib` from their own directory). Scripts that read
the workbook need `./.venv/bin/python`; the rest run on plain `python3`.
Nothing here commits, merges or pushes.

## Order of operations

| Step | Command | Produces |
| ---- | ------- | -------- |
| 0. Snapshot the corpus | `./.venv/bin/python sweep_tools/corpus_rows.py WORK` | `rows.json`, `tracked_slugs.txt` (from row URLs) |
| 1. Datatracker window | `python3 sweep_tools/fetch_recent.py WORK SINCE` | `dl/recent.json` — SINCE = last *document* sweep |
| 2. Keyword screen | `python3 sweep_tools/filter.py WORK > WORK/candidates.txt` | `cand.json`, strong + weak lists |
| 3. Take-in-full authors | `python3 sweep_tools/authors.py WORK` | person-id + prefix gaps |
| 4. Tracker recall check | `python3 sweep_tools/tracker_diff.py WORK SINCE` | read_now drafts we missed |
| 5. Mailing lists | `python3 sweep_tools/lists.py fetch WORK 02-Nov-2026`, then `summary`, `thread`, `chairs` | threads, untracked drafts named, governance mail |
| 6. Governance | `python3 sweep_tools/governance.py groups SINCE` · `milestones oauth wimse …` · `minutes WORK 127` · `drafts SLUG…` | charters, milestones, minutes text, IESG/RFC state |
| 7. Web sources | `python3 sweep_tools/web_sources.py WORK` | new blog posts, handbook gaps, manifest diff, Flanagan posts |
| 8. State audit | `python3 sweep_tools/revcheck.py WORK` | stale revisions, retitles, expiry, Replaced, RFCs |
| 9. Triage (by hand) | write `WORK/picks.txt`, then `python3 sweep_tools/picks.py WORK` | `picks.json`, `meta.json` (dates, author names) |
| 10. Narration (by hand) | copy `sweeps/notes_2026_11_30.py` to `sweeps/notes_<date>.py` and rewrite every field | the sweep's decisions |
| 11. Graph prep | retarget curated JSON nodes for renamed/moved rows (see `apply.py` docstring) | no node forks |
| 12. Write rows | `python3 sweep_tools/apply.py WORK sweep_tools/sweeps/notes_<date>.py` | edited `build.py` |
| 13. Manifest (if changed) | `python3 sweep_tools/manifest_sync.py "re-synced <date>"` | `MISSION_FAMILY` regenerated |
| 14. Build | edit Index-tab descriptions by hand, then `build.py`, `validate.py`, `build_graph.py` (run twice, compare checksums) | workbook + graph |

Then update `CLAUDE.md` (counts, author entries, collisions, watch list, sweep
notes) and memory, and commit on a feature branch.

## Verified

`apply.py` was replayed on the pre-sweep `build.py` (commit `5179db0`) with the
30 Nov inputs and reproduced the committed sweep. The only differences were the
hand-edited Index descriptions and the line-wrap hyphens it now rejoins
("agent-to- tool"). The 23 affected rows from that sweep were fixed the same day.

## Still manual

- Triage against the curation bar, and all narration.
- Re-diffing the abstract of rows more than one revision behind whose title did not change.
- Link-liveness pass on the Control Plane blog (`curl -sL`, never urllib — 308s).
