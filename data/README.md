# data/

| File | What |
|---|---|
| `olrs_scores.csv` | v3 scores, Black 1–5 and Red belt LPU entries, plus three split rows (178) |
| `olrs_scores_other_belts.csv` | v3 scores, all other belts (696) |
| `inputs.csv` | Audit ledger. One row per input per scored lock, and one row for each UNSCORED lock naming the missing input. Columns: `lpu_id, lock, row, input, value, rule_id, source_url, source_quote_or_locator, source_type, archive_url, date_accessed`. |
| `blackbelt_part_counts.csv` | sourced part counts for Black-belt locks (lpu_id, lock, input, value, source_url, source_type, confidence_note) |
| `history/` | v1 and v2 versions of both score files |
| `lpu_snapshot.json` | input for `src/olrs.py` |

CSV columns: `lpu_id, belt, lock, rows, mastered, adjustments, blocker, bits, LDS, status, missing_input, sources`.

One LPU row can be split when its models do not share a sourced count. The original id stays on the model the source actually counts. The other model gets that id plus a suffix, so the LPU row is still traceable. `1a7a23d4` is Abloy Disklock Pro (TOOOL, 11 discs, LDS 56). `1a7a23d4-novel` is Abloy Novel and is UNSCORED: Lockwiki says cylinders use 11 or 9 discs, and a gallery image is a 6-disc Novel. `9094ca58` is MIWA E6 (6 key dimples). `9094ca58-83ec` is MIWA 83EC (4 key dimples). Neither has a magnet-tumbler count. `2ff8a738` is the S&G 4440 series, with no series count. `2ff8a738-specimen` is the one picked 4440 in a video description (5 serrated guard levers plus 6 serrated renter levers). Both are UNSCORED. No source states a false gate for the specimen. `ea0efaca` is ABUS Bravus.1000. `ea0efaca-2000` and `ea0efaca-3000` are the other two Bravus levels. All three are UNSCORED. `331c9d36-334` is the Lockwood 334 series and is UNSCORED. The other Lockwood models stay on `331c9d36`. `5958a65b` is the Western Electric 29B (5 levers, LDS 26). `5958a65b-29a` is the 29A and is UNSCORED. `45e3cde7` is the ASSA 600 oval and is UNSCORED: the write-up body says 6 pins and counter milling, and counter milling alone is not a rank. `45e3cde7-other` is ASSA Max+ Restricted and Ruko 600 and is UNSCORED. `41f9efa2` is Kwikset SmartKey Gens I and II. `41f9efa2-gen1` and `41f9efa2-gen2` are those generations. `dd1bf2af` is SC1 gen I. `06ddb074` is generation III. `06ddb074-gen4` and `06ddb074-gen5` are generations IV and V. All of those SmartKey rows are UNSCORED.

`lpu_snapshot.json` is a trimmed copy of the LPU belt-explorer `data.json` (Lockpickers-United/lpu-belt-explorer, `apps/web/src/data/data.json`, fetched 2026-11-10). It keeps only `id, belt, makeModels, version, lockingMechanisms, features, notes` for the 1,124 entries. The full file is 2.8 MB, sha256 `f40a21dfb705091bb8017d6b05d1d80cf3347446d2469e8095bd677e098bd11c`. The LPU repo is released under the Unlicense. To rescore against newer LPU data, download a new `data.json` and run `python3 src/olrs.py --data path/to/data.json`.
