# OLRS rules (canonical spec)

Version **3.3.7**. The last rule change was 3.3.0 (2026-11-19). 3.3.1 to 3.3.7 did not change the rules. The scorer is `src/olrs.py`. The numbers it publishes are `data/olrs_scores.csv` and `data/olrs_scores_other_belts.csv`. 3.0.0 was the audit package of the unmodified v3 scores. 3.1.0 changed four rules, 3.2.0 added R27, and 3.3.0 added R28 and R29. Those changes are marked below.

Each rule has a stable id. A dispute cites the id (`AUDIT.md`).

Where `README.md`, `src/olrs.py`, and `CHANGELOG.md` do not say the same thing, the conflict is written here as **DISAGREEMENT** and is not resolved. The published scores are whatever `src/olrs.py` writes. Open decisions from `OPEN_QUESTIONS.md` are marked **OPEN** at the rule they affect.

The Grandmaster threshold (760) and the "max 2 per product line" cap are summary statistics. They are not inputs to a lock's LDS.

## What enters the formula

**R1. No estimate.** Every input that determines a score has to cite a source. If any input is unknown, the lock is **UNSCORED** and that missing input is named. Nothing is filled in by guesswork. LPU variants are scored as separate rows.

**R2. Active parts, n.** For each row, n is the active parts in that row minus the mastered parts, and n is at least 1.

**R3. Mastered count.** A stated exact count is used. "Unmastered", "no mastered", or "zero mastered" means 0. Mastering not mentioned means 0, and the score file says `(none stated)`. If the page says master or VPI but the count is missing or not a single integer, the lock is UNSCORED.

**R4. Positions per part, s.** The table value is used unless R5 overrides it.

| kind | pin | dimple | lever | disc | slider | wafer | pump | magnetic | rotary tumbler (MIWA) |
|---|---|---|---|---|---|---|---|---|---|
| s | 6 | 5 | 5 | 6 | 4 | 5 | 4 | 2 | 4 |

Sidepins use the slider row (s = 4). `src/olrs.py` maps LPU "Sidepins" to slider.

**R5. Manufacturer override of s.** A table value is replaced only by a cited manufacturer figure for that lock. A teardown depth count is not a manufacturer figure. The Western Electric 30C keeps table s = 5; Matt Blaze's 6 depths are not used.

**R6. Shape rank and feedback f.** The worst sourced shape in the row sets the rank. f is the decimal literal in `src/olrs.py` (not a repeating fraction). The README repeats this table:

| rank | shape | f |
|---|---|---|
| 1 | standard | 1.000 |
| 2 | serrated | 0.833 |
| 3 | spool / mushroom | 0.667 |
| 4 | T-pin / T-spool | 0.500 |
| 5 | barrel or gin drivers with matched countermilling | 0.333 |
| 6 | false gate | 0.167 |
| 7 | reached only through adjustments; magnetic is always 7 | 0 |

**R7. A shape has to be stated.** The scorer does not assume standard pins. "All standard", "standard pins", "standard drivers", or "regular pins" must appear. Magnetic is always rank 7. Barrel or gin without matched countermilling is not in the table, so the lock is UNSCORED. A disc with no false-gate statement still takes the rank-6 floor (R13).

## Formula

**R8. One row.** Let f be the value from R6, s the value from R4 or R5, and n the value from R2.

- q = (1 + f) / 2
- c = s^(1 − f) · (log2 s)^f
- if f = 1, P_row = c · n
- otherwise P_row = c · (1 − q^n) / (q^n · (1 − q))

**R9. More than one row.** The scorer multiplies. P = P_row1 · P_row2 · … . Separate sidebars and rows that are released together are entered as separate rows and multiplied.

**Merge. OPEN** (`OPEN_QUESTIONS.md` question 10). The first README said rows that can be held set independently are merged by adding their n and treating them as one row. The current README does not say that. `src/olrs.py` has no merge operation. It always multiplies the rows it is given. Where a published score is a single row (both NATO Mersey entries are one lever row, not two), that is how the input was entered. Whether such rows should be merged or added instead of multiplied waits for bench test BT-3 (decision 2026-12-26). Until then the scorer multiplies. `--verify` multiplies the rows in `data/inputs.csv`, which are the rows the scorer used.

**R10. Blocker.** A blocker is a part that gives no feedback until everything else is set. It multiplies P by 4. On an LPU page, the tags "Disc controller" and "Interactive element" count as a blocker. No such tag means no blocker, unless R17 applies to that lock. The tag is not inferred from the brand.

**R11. The score.** W = log2(P). LDS = round(100 · (W − 3) / 20), then clamped to 0–100. The `bits` column is W rounded to two decimal places for display. The LDS uses the unrounded W. `round` is Python's round.

## Adjustments

Adjustments change the rank (or, for R18, the kind and s) before R8 runs. In `data/inputs.csv` the `rank` value is the rank that enters R8, after these adjustments. The `adjustment` rows name the rules. `--verify` does not apply them a second time.

**R12. Lever +1.** A lever row's rank is increased by 1, then capped at 7. A false-gated lever row is rank 7.

**R13. Disc floor.** A disc-detainer row's rank is at least 6.

**R14. Protec-type +1.** LPU feature "Disc blocker system" adds 1 to the disc rank, then the rank is capped at 7. This is separate from the R10 blocker tag "Disc controller". Abloy Protec2 has both: rank 7 and a blocker.

**R15. Three or more dimple rows.** A dimple lock needs a stated row count. If that count is 3 or more, rank increases by 1 (the restricted-keyway adjustment), then capped at 7. The v2.3 broader keyway rule ("more than one wall", plus tool and exit-cut tests) was not adopted. See CHANGELOG v2.

**R16. A sourced input replaces a check value.** The eight reference checks are formula tests. If a published source disagrees with a check example, the score uses the source and the check is re-based. Checks are not kept by fiat. The v3 re-base of Fichet 450 (2 × 5 wafers, no fence blocker, check 52 → 57) still stands. The v3 re-base of ASSA Twin 6000 (serrated side pins scored as rank-2 sliders, check 55 → 40) was withdrawn in 3.2.3: serrations are not a slider rank, so those rows are UNSCORED. The arithmetic of 6 pin rank 5 × 5 slider rank 2 is still 40. It is a formula check only, not the lock's score.

**R17. Detector or lever-freeze.** A documented detector or lever-freeze is an R10 blocker (×4), and only for the lock a patent or a teardown documents. It is never inferred from the brand. Applied in v3:

- Chubb "Definitive" (detector, 1847 design)
- NATO Mersey 10-lever (bolt block, Lockwiki)
- Western Electric 30C (serrated tumbler lock, Matt Blaze teardown)

**R18. MIWA rotary tumblers.** MIWA U9 and MIWA PR are rotary tumblers, not levers. s = 4 from the MIWA catalogue (a manufacturer figure, R5). The lever +1 (R12) is not applied. The rank comes only from a source. U9 uses the LPU false-gate tag, so rank 6. PR has no shape source, so it is UNSCORED.

## Unranked shapes and UNSCORED

**R19. Outside the rank table.** A shape the rank table does not name makes the lock UNSCORED. The scorer does not force it into a nearby rank.

**Sprung sliders are ranked by gate shape. PROVISIONAL** (resolved 2026-11-18, `OPEN_QUESTIONS.md` question 1). A false gate is rank 6. The score rows that use this rule have `provisional=yes`. It waits on the bench test of interactive-element feedback (does the spring remove feedback, or only change it to a scrub). Until that test, treat those LDS numbers as provisional.

**Trap at rank 6 is PROVISIONAL and is not applied.** v2.3 put trap at rank 6 until a stack-reset test. v3 and 3.1.0 still leave trap outside the rank table, so no score row carries the flag for trap. The same `provisional` column is what will carry it if a later decision applies trap = 6.

**R28. Mushroom pins. Resolved 2026-11-19, approved by Connor.** A mushroom pin is rank 3, the same rank as a spool. A row whose pins are all spools, all mushrooms, or both is one rank-3 row. It is not a mixed-pin row. Mushroom together with a different rank is a mixed-pin row and is scored only under R29.

**R29. Mixed pin ranks. Resolved 2026-11-19, approved by Connor.** Each pin keeps its own rank when the source states the count of every pin type in the row, for example "3 spools, 2 regular pins." If any type's count is not stated, the row stays UNSCORED. "Usually" and "typically" are not counts. Conflicting counts are recorded and not picked. A title is not a source.

All the pins share one s, the position count of the mechanism. Let n_i be the stated count of type i and f_i its rank-table f. The active count is A = sum(n_i). The count that enters the formula is n = max(1, A − mastered), the same net used for a one-type row. The effective feedback is

f_eff = sum(n_i × f_i) / A

Then q = (1 + f_eff) / 2, c = s^(1 − f_eff) × (log2 s)^f_eff, and P = c × n when f_eff = 1, otherwise P = c × (1 − q^n) / (q^n × (1 − q)). A row of one pin type uses that type's f, so its LDS is unchanged.

A shape with no rank (torpedo, shark fin, anti-picking pins, tapered, tree, counter milling alone, overmilling, and the other R19 shapes) makes the row UNSCORED if it is one of the stated pins. Serrated pins keep rank 2. Serrated sliders and levers stay outside the rank table. Barrel or gin pins use the rank-table entry: rank 5 only with matched countermilling. Spool and mushroom together are rank 3, not a mix. `lpu_only` is yes when any of the pin counts or shapes comes only from LPU.

**DISAGREEMENT (which strings count).** The list in the first README was: torpedo, shark-fin, Magic DOM, interlocking, tree and tapered drivers, trampoline, mushroom, bottlenose, forked, graduated spools, rotating gated or finger pins, sprung sliders, opposing overset, pyramid, trap elements, butterfly and profile discs, active elements. R28 took mushroom out of that list.

The scorer's `UNRANKED` list also matches these strings, which that list does not name: recessed, anti-bump pin, as pins, pfaffenhain, dom torpedos, trap pin. It matches each string from the start of a word, with a space or a hyphen, so `shark-fin` matches and "interactive element" does not match `active element`. It matches `finger pin` and `fingerpin` even when the word "rotating" is absent. R27 overrides that token: those pins are sliders, not an unranked shape.

**R27. Rotating finger pins. Resolved 2026-11-19, approved by Connor.** A rotating finger pin is a slider, the same treatment already used for ASSA Twin v10's non-rotating finger pins. The rank is the slider gate rank: a stated false gate is rank 6. A score that uses this rule is `provisional=yes`. If the gate shape is not stated, or any other input is not sourced, the lock stays UNSCORED and the missing input is named. Rotating gated pins (Medeco) are not this rule. Anti-picking pins stay outside the rank table.

On 2026-11-19 the Black rows that name rotating finger pins (ASSA Twin Combi, Ruko Combi, IKON SK6) did not have every other input. Twin Combi's finger pins are serrated, which is not a slider rank. The gin-driver Twin Combi row has no pin count. IKON SK6's drivers are tapered, which stays unranked, and the published counts conflict. None of them received a score. Twin v10 stays 55 and is not marked provisional. That score predates R27.

**Finger pins, resolved.** The list in the first README put finger pins with the unranked shapes. R27 picks the slider side. The other strings in that disagreement are unchanged.

**R20. Other reasons a row is UNSCORED.** Any one of these is enough. The score file names one missing input.

- Locking mechanism not listed, or the mechanism has no row in the s table.
- More than one mechanism and the per-row counts or the row relationship is not sourced.
- Pin-in-pin inner and outer counts are not both sourced.
- n is missing or ambiguous. A **bounded** range is scored under R26. An open-ended count (`>=`, `<=`, "or more", "up to", a trailing plus) stays UNSCORED.
- Dimple row count not stated (R15).
- Barrel or gin without countermilling (R7).
- Slider, lever, wafer, or pump shape not stated (R7).

**R23. Source order. Resolved 2026-11-18** (`OPEN_QUESTIONS.md` question 5). An input is taken from the first of these that states it: manufacturer document, patent, published teardown, wiki. An LPU page is allowed only when none of those exists for that input. Every input that is only from an LPU page has `source_type` `LPU page` and `lpu_only=yes` in `data/inputs.csv`. A score row that depends on any such input has `lpu_only=yes` in the score CSV. Author worksheets and check examples stay labeled as such. They are not upgraded. A check example does not survive a conflict with a source above it (R16).

**DISAGREEMENT (sources the README does not name).** CHANGELOG v2 adopted author-worksheet inputs. v1–v3 cite Lockwiki. Neither a worksheet nor a wiki is in the README's sourcing sentence. Those inputs stay labeled as `author worksheet` or `wiki` in `data/inputs.csv`. They are not relabeled.

**R24. NATO Mersey 14 blocker. Resolved 2026-11-18** (`OPEN_QUESTIONS.md` question 2). Lockwiki describes the bolt-locking mechanism as common to the family. 3.1.0 counts it as an R17 blocker on the 14-lever as well as the 10-lever. The reference check moved 72 → 82. `--check` prints that note.

**R25. Lever ties. OPEN** (`OPEN_QUESTIONS.md` question 3). There is no lever-quality input. At rank 7 a lever lock's LDS moves with lever count, with the number of rows, and with a blocker, and almost nothing else. Differs, tolerances, curtains, and materials are not inputs. Whether that is acceptable is undecided. It is not a term in the formula.

**R26. Bounded ranges.** When the part count or the mastered count is a range with both ends stated, score both ends. `LDS_low` is the lower score, `LDS_high` is the higher score, and `LDS` is `LDS_low`. Status is `SCORED_RANGE` when the two scores differ. Mastered parts are removed from the first row, then the next, and each row stays at least 1 (the same subtraction already used for the Fichet 1-mastered row). An open-ended range stays UNSCORED (R20). Abloy Protec, Exec, and Sentry (9 or 11 discs) are scored this way. Abloy Classic is scored on the manufacturer's "5 to 11", not on the formula-check value 9.

## Reference checks

The eight v3 checks, and the two superseded v1 checks, live in `README.md` and in `REFS` / `REFS_V1` in `src/olrs.py`. `python3 src/olrs.py --check` must reproduce them. They are tests of R8–R11 and of the re-based inputs in R16. A check example is not, by itself, a source for a different lock (R16).
