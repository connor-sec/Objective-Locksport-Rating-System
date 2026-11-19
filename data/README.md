# data/

| File | What |
|---|---|
| `olrs_scores.csv` | v3 scores, Black 1–5 and Red belt LPU entries (175) |
| `olrs_scores_other_belts.csv` | v3 scores, all other belts (687) |
| `inputs.csv` | Audit ledger. One row per input per scored lock, and one row for each UNSCORED lock naming the missing input. Columns: `lpu_id, lock, row, input, value, rule_id, source_url, source_quote_or_locator, source_type, archive_url, date_accessed`. |
| `blackbelt_part_counts.csv` | sourced part counts for Black-belt locks (lpu_id, lock, input, value, source_url, source_type, confidence_note) |
| `history/` | v1 and v2 versions of both score files |
| `lpu_snapshot.json` | input for `src/olrs.py` |

CSV columns: `lpu_id, belt, lock, rows, mastered, adjustments, blocker, bits, LDS, status, missing_input, sources`.

`lpu_snapshot.json` is a trimmed copy of the LPU belt-explorer `data.json` (Lockpickers-United/lpu-belt-explorer, `apps/web/src/data/data.json`, fetched 2026-11-10). It keeps only `id, belt, makeModels, version, lockingMechanisms, features, notes` for the 1,124 entries. The full file is 2.8 MB, sha256 `f40a21dfb705091bb8017d6b05d1d80cf3347446d2469e8095bd677e098bd11c`. The LPU repo is released under the Unlicense. To rescore against newer LPU data, download a new `data.json` and run `python3 src/olrs.py --data path/to/data.json`.
