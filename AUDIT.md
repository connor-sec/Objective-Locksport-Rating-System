# Auditing an OLRS score

Version 3.1.0. The rules are `RULES.md`. The inputs are `data/inputs.csv`. The scores are `data/olrs_scores.csv` (Black and Red, 175 rows) and `data/olrs_scores_other_belts.csv` (other belts, 687 rows). A `SCORED_RANGE` row publishes `LDS_low` and `LDS_high`; `LDS` is the lower one. `lpu_only=yes` means the score uses an input that only an LPU page states. `provisional=yes` means the score uses the sprung-slider rule, which is waiting on a bench test.

## Check one row

1. Take the row in either score CSV. Note `lpu_id`, `status`, `LDS`, `bits`, `blocker`, and `missing_input`.
2. In `data/inputs.csv`, keep every row with that `lpu_id`.
3. For a **SCORED** lock, each formula row has `n`, `s`, and `rank`. The lock also has `mastered`, `blocker`, and `adjustment`.
   - `n` is already net of mastered (R2). Do not subtract `mastered` again.
   - `rank` is the rank that enters the formula, after adjustments. Read `adjustment` to see which rules moved it. Do not add those adjustments again.
   - `s` is the positions value actually used (R4, or R5 when a manufacturer figure replaces the table).
4. Open `source_url`. If the live page is gone, open `archive_url`. The quote or the page-and-section is `source_quote_or_locator`. `date_accessed` is the day that archive lookup was made (2026-11-19 for the 3.0.0 ledger).
5. Recompute, using R8–R11:
   - For each formula row, compute P_row from `n`, `s`, and `rank`.
   - Multiply the row values (R9).
   - If `blocker` is `y`, multiply by 4 (R10).
   - W = log2(P). LDS = round(100 · (W − 3) / 20), clamped to 0–100.
   - `bits` in the CSV is W to two decimal places. The rounding of LDS uses the full W.
6. For an **UNSCORED** lock there is one ledger row. Its `value` is the missing input named in the score file. Confirm the lock really lacks that input, and that the gap is not an estimate that was left blank on purpose (R1).
7. Or run the same comparison for every lock:

```
python3 src/olrs.py --check
python3 src/olrs.py --verify
```

`--verify` rebuilds LDS, bits, status, and blocker from `data/inputs.csv` and diffs them against the two score files. It does not rewrite those files. Python is pinned at 3.12.3 in `.github/workflows/olrs.yml`.

## What counts as a source

Prefer the source that states the input, in this order. The order matches the rules: a manufacturer figure is the only thing that may replace s (R5), and a published source replaces a check example (R16).

1. **Manufacturer** document or catalogue. The only source that may replace a table s (R5).
2. **Patent**.
3. **Published teardown** (a disassembly that states a count, a shape, or a blocker, including a TOOOL technical PDF used that way).
4. **Wiki** (Lockwiki). Used for many v3 inputs. The README's sourcing sentence does not name wikis (**DISAGREEMENT**, R23). Labeled `wiki`. A wiki citation is not relabeled as the patent it mentions unless that patent is the source URL.
5. **LPU page** (the lock page or its version text). **Last** (R23, resolved 2026-11-18). Allowed only when nothing above states that input. `lpu_only=yes`.
6. **Author worksheet** (`archive/lds_v22.py`, `user-files/mk_worksheets.py`). Used where CHANGELOG v2 says so. Not in the README's sourcing sentence. Labeled `author worksheet`.
7. **Check example** (the OLRS task-spec reference inputs). Kept only where no source above conflicts (R16). Labeled `check example`.

`rule table` is not a document about the lock. It marks a value taken from R4, R6, or an adjustment rule (the s table, the lever +1, the disc floor).

An input that is only a worksheet, or only a check example, says so in `source_type`. No source was invented for this ledger. `archive_url` is `none` when the value has no URL or when archive.org had no snapshot and a save did not succeed.

## File a dispute

Open a GitHub issue with the **Score correction** template (`.github/ISSUE_TEMPLATE/score_correction.md`). One lock, one input, one source. The template asks for:

- `lpu_id`
- the input (`n`, `s`, `rank`, `mastered`, `blocker`, or `adjustment`)
- `rule_id` (R1, R2, …)
- the proposed value
- the source URL, plus the quote or the page and section

A range, or a guess, does not become a score. "Feels harder" can be a comment. It cannot change a number. A formula change uses the **Formula proposal** template and has to show the effect on all 8 reference checks.

## How a dispute is resolved and versioned

This is semantic versioning, starting at 3.0.0. The older names v1, v2, and v3 are the pre-semver series in `CHANGELOG.md`.

- A **rule** change (anything in `RULES.md` that can move a score) is a **minor** version: 3.1.0, 3.2.0.
- A **data** correction (a wrong input, the rules unchanged) is a **patch** version: 3.0.1, 3.0.2.
- A change that would make old LDS numbers mean something else, rather than correct them under the same rules, is a **major** version.

An accepted change:

1. Updates `src/olrs.py` (scores are not edited by hand).
2. Regenerates both score CSVs with `python3 src/olrs.py`.
3. Updates the matching rows in `data/inputs.csv`.
4. Keeps `--check` and `--verify` passing, or re-bases a check under R16 and says so.
5. Adds a `CHANGELOG.md` entry that lists every lock whose score moved, old → new.

Tag the release that matches `VERSION` after it is merged. 3.0.0 is the audit package of the existing v3 scores. It should be tagged `v3.0.0`.

## Known weaknesses

These are limits of the v3 scores, not things this package fixed.

- **Coverage.** Black and Red: 24 exact scores, 6 ranges, 145 unscored, out of 175. Other belts: 28 exact, 6 ranges, 653 unscored, out of 687. Most rows are still UNSCORED because a count or a shape was not sourced.
- **Lever ties.** At rank 7, lever locks with the same count and no blocker share one LDS. The Yale 5-lever sashlock and the Chubb 110 both score 26. R25 is OPEN. Differs, gate tolerances, curtains, and materials do not move the score. See `research/lever_research.md`.
- **Circular sources.** The Abloy Classic check (n = 9, LDS 38) is **formula check only**. The lock is scored as the manufacturer's range, 5 to 11 discs (LDS 22–46). Abloy's page says "Asymmetrical 5 to 11 Disc", and Lockwiki says 5 to 11. The Kaba Penta check (17 dimple, rank 4, LDS 39) is **formula check only**; no scored row uses 17. Master Lock #5 "standard" pins are cited to LockEpedia ("the W1 cylinder, which contains 4 standard pins"); the manufacturer page confirms the 4-pin W1 count and does not say "standard". BiLock's 2 × 6 false-gate geometry is stated by Lockwiki and by Datagram & King, *Beating the BiLock*; the 62 is the formula on those inputs, and the lock is scored 62 with `provisional=yes`. Rows that rest on the author's worksheet rather than a manufacturer, patent, teardown, or wiki: ASSA 700 (n = 7), ABUS 55/30, American 1100, PACLOCK 90A, PACLOCK 90A Pro, ABUS C83. The ledger labels these `author worksheet`.
- **No outcome validation.** The public comparison that does exist does not support the score. Spearman correlation of the fitted difficulty with the LDS is **0.12** (32 scored locks), and the 95% interval **−0.08 to 0.34** crosses zero (`research/empirical/results.md`). There is still no usable public record of failed attempts. The bench study in `research/empirical/data_collection_design.md` is the main step from here to a credible number. Treat every score as a draft.
