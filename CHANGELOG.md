# Changelog

All score changes are listed as old → new. Summary lines use the same rules each time: 55+/68+ counts and the top 15 with max 2 per product line. Old summaries were reported against the threshold of the time (920). The threshold is now 760.

From 3.0.0 onward the version numbers are semantic versions. A rule change is a minor version. A data correction is a patch. The v1, v2, and v3 headings below are the pre-semver series.

## Unreleased

No rule change. No score moved.

- Web page: `index.html` replaces `docs/index.html`. It estimates a picker's title from their best 15 locks and looks up any lock. It reads the score files directly.
- `ROADMAP.md` added. The README and the roadmap say how to run the web page locally.
- Bench test BT-3 is designed and its decision rule is fixed: are two sidebar rows independent? See section 5 of `research/empirical/data_collection_design.md`. R9 keeps multiplying until it is run (`OPEN_QUESTIONS.md` question 10).

## 3.3.7: 2026-12-26, 8-slider BiLock rows

Approved by Connor. No rule change. The patch version moves 3.3.6 → 3.3.7. Top 15 stays 903. Two LDS moved.

| id | Lock | 3.3.6 | 3.3.7 |
|---|---|---:|---:|
| 0b1a28ce | BiLock 8, 0–2 mastered | 24–31 | 35–45 |
| 1ca633a8 | BiLock 8, 3–4 mastered | 15–19 | 24–28 |

Both were one row of 8. They are now 2 × 4. The Australian Lock Company brochure gives its 8 and 12 pin designs two sidebars, says each row of pins has its own sidebar, and says the pins have false holes. The 4 per row is derived, not quoted. Security Snobs says the short 8 pin key lacks 2 cuts on each side, and the 12 pin has 6 per side. Both rows stay provisional, and `lpu_only` stays yes because the mastered count is only from LPU. No archive copy of the two pages was made.

The changes below moved no score.

- The LPU reader no longer reads a negated shape as that shape: "no spools" and "no serrated pins" are not shapes, and "does not have false gates" is not a false gate.
- `gin`, `barrel`, and the unranked shapes match from the start of a word. "Original" is not a gin driver, and "interactive element" is not an active element. `shark-fin` matches `shark fin`.
- R29 is enforced for every pin rank, not only mushroom. A row that states more than one rank is UNSCORED unless a sourced override gives the count of each type.
- R20 is enforced when an open-ended count also contains a range. "Up to 6-7 pins" is UNSCORED.
- The checks also run on every push to `main`.
- Docs: the README shows the formula, the f table, and a worked example. `RULES.md` no longer says the current README has a merge rule or a list of unranked shapes. Both were in the first README only. Whether rows held independently should be merged is still undecided.
- Empirical study corrected. `spearman()` did not average tied ranks, and the run used the first v3 scores. The correlation of fitted difficulty with the LDS is 0.12 → 0.16 (36 locks, 95% interval −0.03 to 0.37). It still crosses zero, so it still does not support the score. The first run is kept in `research/empirical/results.md`.

## 3.3.6: 2026-11-19, White Master locks scored

Decision by Connor. No rule change. The patch version moves 3.3.5 → 3.3.6. Top 15 stays 903. No earlier LDS moved.

Connor: "Score all those master locks." The ruling is only these seven White rows. The LockEpedia sentence is not extended further.

- Master Lock #1 (`5a91e6a5`), #2 (`38289b36`), #3 (`562e964e`), #4 (`dff62f52`), #6 (`f10deed6`), and #8 (`79adf554`) UNSCORED → 2. Each page: "Non-rekeyable, 4-pin W1 cylinder helps prevent picking." Shape: LockEpedia, "This lock uses the W1 cylinder, which contains 4 standard pins," applied by Connor. No mastered count, so n=4. `lpu_only` no.
- Master Lock #7 (`4bbeeb48`) UNSCORED → 2. Its page: "Non-rekeyable, 4-pin W7 cylinder helps prevent picking." The #7 uses the W7, not the W1. Connor still applies the same standard-pin sentence, and only to this row. No mastered count. `lpu_only` no.
- White is 8 SCORED, 0 SCORED_RANGE, 10 UNSCORED.

## 3.3.5: 2026-11-19, White-belt data

No rule change. No LDS moved. The patch version moves 3.3.4 → 3.3.5. Top 15 stays 903.

- White stays 1 SCORED, 0 SCORED_RANGE, 17 UNSCORED. Master Lock #5 (`c800618f`) stays 2.
- Master Lock #1, #2, #3, #4, #6, and #8 stay UNSCORED. Each product page says "Non-rekeyable, 4-pin W1 cylinder helps prevent picking." That is not a pin shape. LockEpedia's "4 standard pins" sentence stays on the No. 5 and is not copied.
- Master Lock #3 (`562e964e`): Lockwiki archive `20241111173841` loads and says "# of Components 4." It does not say standard.
- Master Lock #7 (`4bbeeb48`) stays UNSCORED. The page says "Non-rekeyable, 4-pin W7 cylinder helps prevent picking." The W7 is not the W1.
- ALPHA 1000 10mm (`9423b4a4`) stays UNSCORED. The version says "10mm (2pins)." Standard is not stated. The 15–35mm row stays open because it says "up to."

## 3.3.4: 2026-11-19, Yellow decisions recorded

Decisions by Connor. No rule change. No LDS moved. The patch version moves 3.3.3 → 3.3.4. Top 15 stays 903.

- Master Lock 140 (`2455f0ae`) stays UNSCORED. "May" is not a count, and the spool accounts conflict.
- Defiant interior (`5f600c8e`) stays 5.
- Master Lock 130 / 9130 EURD (`866660d6`) stays UNSCORED and is not split.
- Master Lock 930 (`759d0d0f`) stays UNSCORED. The 930DPF and 930DLHPF 5-pin count is not copied.
- Yellow stays 4 SCORED, 0 SCORED_RANGE, 68 UNSCORED.

## 3.3.3: 2026-11-19, Yellow-belt data

No rule change. The patch version moves 3.3.2 → 3.3.3. Top 15 stays 903. No earlier LDS moved.

- GEZE Standard (`6a51a8b7`) UNSCORED → 3. LPU version: "5 standard pins." `lpu_only` yes. Not provisional.
- Defiant interior (`5f600c8e`) stays 5. Version: "1 spool, 4 regular pins." Other guts do not name the interior pinning.
- Master Lock 140 (`2455f0ae`) stays UNSCORED. The series page says "The 4-pin cylinder prevents picking." Lockwiki says a spool "may" be present or absent. "May" is not a count. Archive `20250728070025` loads and contains that sentence.
- Master Lock 130 (`866660d6`) stays UNSCORED. The 130D page says a 4-pin cylinder. The pin shape is not stated, and 9130 EURD is not named on that page.
- Master Lock 930 (`759d0d0f`) stays UNSCORED. 930DPF and 930DLHPF are 5-pin cylinders. Those names are not this row.
- American 5200 bump stop (`a0d1bf97`) stays UNSCORED. A5200N is "APTC12/5 pin." The version adds an anti-bump pin, which stays unranked.
- Yellow is 4 SCORED, 0 SCORED_RANGE, 68 UNSCORED.

## 3.3.2: 2026-11-19, Green decisions recorded

Decisions by Connor. No rule change. The patch version moves 3.3.1 → 3.3.2. Top 15 stays 903. No earlier LDS moved.

- Master 6835 (`366d5f50`) UNSCORED → 10. Table: "W6000/5 pin." Overview: "Master Lock uses a 5 spool pin tumbler cylinder." Connor applies that spool sentence to this version. `lpu_only` no.
- Master S6835 (`366d5f50-s6835`) is the new row. Table: "W401/6 pin." The same spool sentence is the shape, by the same decision. LDS 12. `lpu_only` no.
- American 1100 (`2ae1e0b8`) stays 8. Lockwiki is recorded: "serrated keypins, as well as serrated and serrated-spool drivers." A1105 is 5 pins and A1165 is 6 pins. Those counts are not picked.
- PACLOCK 90A (`8ad36e8a`) stays 12. ABUS 72/40 (`74a00ae3`) stays UNSCORED, and `74a00ae3-34cs` stays UNSCORED. Master Lock Pro Series (`2bf16de8`) stays UNSCORED.
- The Lockwiki archive `20240818215906` for the Master 410 loads and contains "5 spools and 1 lightly serrated pin." The archive URL is unchanged.
- Green is 7 SCORED, 1 SCORED_RANGE, 152 UNSCORED.

## 3.3.1: 2026-11-19, Green-belt data

No rule change. The patch version moves 3.3.0 → 3.3.1. Top 15 stays 903. No earlier LDS moved.

- Master Lock 410 (`c942490e`) UNSCORED → 11. Lockwiki body: "The 410 LOTO is a 6-pin core containing 5 spools and 1 lightly serrated pin, in random positions." f_eff = 0.6947. `lpu_only` no. Not provisional.
- ABUS 72/40 (`74a00ae3`) stays UNSCORED. Lockwiki: "The 72/40 has 6 pins." BosnianBill: "usually has one standard and five spool pins" and serrated pins have also been seen. "Usually" is not a count. `74a00ae3-34cs` is the 34CS55 and stays UNSCORED. The 6 is not copied.
- Master 6835 (`366d5f50`) stays UNSCORED. The page says "5 spool pin tumbler cylinder" and also lists S6835 as "W401/6 pin." The spool sentence is not picked.
- American 5200 (`81fbd528`) stays UNSCORED. The table says "APTC12/5 pin." The driver shape is not stated.
- PACLOCK UCS (`f54c8493`) stays UNSCORED. The catalog says a 6-pin cylinder and security pins that create "false sets." A false set is not a false gate.
- GOAL P (`ed71438c`) stays UNSCORED. Notes: "6 pins with spool drivers and overmilling." Overmilling is not a rank.
- ABUS W14 (`304df868`) stays UNSCORED. Notes require a Pfaffenhain barrel pin. That shape is not a rank.
- Master Lock Pro Series (`2bf16de8`) stays UNSCORED. The manual says the cylinder "may be combinated with 4, 5, or 6 pins." That is a service option, not a factory count.
- Green is 6 SCORED, 1 SCORED_RANGE, 153 UNSCORED.

## 3.3.0: 2026-11-19, mushroom pins and mixed pin ranks

Rule change, approved by Connor. The minor version moves 3.2.10 → 3.3.0. Top 15 stays 903.

**R28.** A mushroom pin is rank 3, the same rank as a spool. A row that is only spools and/or mushrooms is one rank-3 row.

**R29.** When a source states the count of every pin type, each pin keeps its rank. The row uses one s and f_eff = sum(n_i × f_i) / A, then the usual formula with n = A − mastered. A one-type row is unchanged. A missing per-type count, a conflict, or an unranked shape leaves the row UNSCORED.

- Defiant exterior (`59dab099`) UNSCORED → 7. Version: "3 spools, 2 regular pins." f_eff = 0.8002. `lpu_only` yes.
- Defiant interior (`5f600c8e`, Yellow) UNSCORED → 5. Version: "1 spool, 4 regular pins." f_eff = 0.9334. `lpu_only` yes.
- Lockman Megacross (`9982c0eb`) stays UNSCORED. Version: "9-pins, mushroom drivers." The dimple row count is not stated.
- ALPHA ED (`05298f91`) stays UNSCORED. Notes: "14 pins in 4 directions, standard and mushroom drivers." The 14 is not split by type.
- ABUS 41 (`18ecc45b`) stays UNSCORED. The group sheet says a 5-pin cylinder. An older book says four mushroom pins. The counts are not picked.
- EVVA EPS (`18f3c21f`) stays UNSCORED. A description says mushroom pins. The count is still 5 or 6, and the trap element is not a rank.
- Lockwood 334 (`331c9d36-334`) stays UNSCORED. "Except one standard pin" conflicts with a write-up of five spools, and the lock can be repinned to 6.
- MCM AS6 (`72675596`) stays UNSCORED. Notes state 3 spools and 3 T-pins. The dimple row count is not stated.
- ABUS C73/C83/C90 old pinning (`95a9d73c`) stays UNSCORED. "Mostly standard keypins" is not a count.
- Yale 1000/1500 (`efca4bf9`) stays UNSCORED. The drivers are tapered, which is not a rank.
- BKS Rundzylinder 3100 (`5d5f1d87`) is Unranked and is not in the score files. Version: "mushroom spools." No count and no mechanism.

## 3.2.10: 2026-11-19, Orange-belt data

No rule change. The patch version moves 3.2.9 → 3.2.10. Top 15 stays 903. No earlier LDS moved.

- Eurospec Easi-T (`26315d0f`) UNSCORED → 26. A dealer page body says "5 lever BS3621 mortice deadlock." False gates are the LPU feature, so `lpu_only` yes. Not provisional.
- Defiant (`59dab099`) stays UNSCORED. The version is 3 spools and 2 regular pins. The mixed-pin rule is still deferred.
- Orange is 3 SCORED, 0 SCORED_RANGE, 81 UNSCORED.

## 3.2.9: 2026-11-19, Purple decisions recorded

Decisions by Connor. No rule change. The patch version moves 3.2.8 → 3.2.9. Top 15 stays 903.

- ASSA 600 oval (`45e3cde7`) 21 → UNSCORED. Barrel spools were only in the post title. The body still sources 6 pins and counter milling. Counter milling alone is not a rank. `45e3cde7-other` stays UNSCORED.
- SmartKey is split into five generations. `06ddb074` stays generation III. `41f9efa2` stays the Gens I and II row, with `41f9efa2-gen1` and `41f9efa2-gen2`. `dd1bf2af` stays SC1 gen I. Generations IV and V are `06ddb074-gen4` and `06ddb074-gen5`. None is scored. Serrations and false notches are not a slider rank, and no generation's own source states a count and a rank.
- Anchor Las stays UNSCORED. Desmo 8 mastered stays UNSCORED. Western Electric 29B stays 26, `lpu_only` yes.
- `122b5621` is unchanged. Its barrel and milling tags are the LPU feature list, not a title.
- Purple is 7 SCORED, 2 SCORED_RANGE, 115 UNSCORED.

## 3.2.8: 2026-11-19, Purple-belt data

No rule change. The patch version moves 3.2.7 → 3.2.8. Top 15 stays 903. No earlier LDS moved.

- ASSA Desmo 6 (`039a239f`) UNSCORED → 36. Overview: 3 springless sliders per side, each with two false gates. Not provisional. `lpu_only` no.
- Western Electric 29B (`5958a65b`) UNSCORED → 26. Blaze: five levers. False gates are the LPU feature, so `lpu_only` yes. The 29A is `5958a65b-29a` and stays UNSCORED.
- ASSA 600 barrel (`45e3cde7`) UNSCORED → 21. A picker write-up: 6 pins and counter milling. Max+ and Ruko 600 are `45e3cde7-other` and stay UNSCORED.
- Purple is 8 SCORED, 2 SCORED_RANGE, 114 UNSCORED. No mixed-pin row was found.

## 3.2.7: 2026-11-19, Blue decisions recorded

Decisions by Connor. No rule change. The patch version moves 3.2.6 → 3.2.7. Top 15 stays 903.

- PACLOCK PL410 (`74c225d1`) UNSCORED → 14. Connor identifies the row as the PL410-PRO. 7 spool pins, the same source and rank as the 90A-PRO (`fb5a9eb7`). Not provisional. `lpu_only` no.
- Decisions 1–9 are accepted as recommended. No other score moved. The mixed-pin-row rule is deferred. Lockwood 334 stays UNSCORED.
- Blue is 11 SCORED, 0 SCORED_RANGE, 133 UNSCORED.

## 3.2.6: 2026-11-19, Blue-belt data

No rule change. No score moved. The patch version moves 3.2.5 → 3.2.6. Top 15 stays 903.

- Blue stays 10 SCORED / 0 SCORED_RANGE / 134 UNSCORED. `lpu_only` on a scored Blue row stays 8. Nothing new was scored.
- Recorded counts that the rules do not score: ABUS D10 (10, anti-picking), Bravus 1000/2000/3000 (split; trap element), CISA C3000 (6, variable shape), ISEO F6 (6, picking-resistant), DOM ix 5KG (5 active, anti-picking and torpedo), Integrator (7, shape unstated).
- Conflicts recorded and not picked: EVVA EPS, Fontaine, Lockwood 334 (split as `331c9d36-334`). Yale 500's 5 pins are not copied onto Yale B. Kryptonite Evolution's 5 discs and the Magmaus SDL50's 10 discs are not copied onto the combined rows.

## 3.2.5: 2026-11-19, Brown decisions recorded

Decisions by Connor. No rule change. No score moved. The patch version moves 3.2.4 → 3.2.5. Top 15 stays 903.

- Gerda HSS (`594b1a1c`) stays 38. The picker write-up is accepted.
- Mauer President 71111 (`b9b7ba7c`) stays UNSCORED. Both counts are recorded: snapshot "7 lever", Niche Locks "8 Lever".
- Lowe and Fletcher 3007 (`8625f848`) stays UNSCORED. Both counts are recorded and neither is picked: snapshot "7 lever", a listing that covers an 8-lever and an 11-lever 3007.
- ABUS Plus, no butterfly (`b8350900`) and ABUS X-Plus (`c9d6d06d`) stay UNSCORED. "Typically" and "I believe" are not accepted.
- ASSA Desmo RCX (`93c49314`) stays UNSCORED. The 8-slider Desmo false gates are not copied onto it.
- Fichet 450 / 484, 4–6 mastered (`58cbc037`) stays levers and stays UNSCORED.

## 3.2.4: 2026-11-19, Brown-belt data

No rule change. The patch version moves 3.2.3 → 3.2.4. No earlier LDS moved. Top 15 stays 903. Brown scores are not in the top 15.

- ASSA Desmo 8 (`1459e2c6`) UNSCORED → 45. Lockwiki: two groups of 4 unsprung sliders with false gates. Not provisional.
- Gerda HSS (`594b1a1c`) UNSCORED → 38. Picker write-up: 9 discs with false gates.
- Brown is 5 SCORED, 3 SCORED_RANGE, 77 UNSCORED. `lpu_only` on a scored or ranged Brown row stays 6.

## 3.2.3: 2026-11-19, serrated side pins are not sliders

Decisions by Connor. Data only, no rule change, so the patch version moves 3.2.2 → 3.2.3.

- Bramah (`c640fe2c`) stays UNSCORED. The shallow notch is not a false gate.
- S&G 4440 specimen (`2ff8a738-specimen`) stays UNSCORED. The series "False gates" tag is not applied to it.
- Serrated side pins are not a slider rank. Every Twin 6000 row that scored them that way is UNSCORED. The missing input is the slider gate shape.

| LPU id | Belt | Old | New |
|---|---|---:|---|
| 55053299 | Black 1 | 40 | UNSCORED |
| 104776ef | Black 2 | 40 | UNSCORED |

No other belt has a Twin 6000 row scored that way. Red `6033c67a` and Black `f777a3f2` were already UNSCORED (sidebar has no position count). Top 15 stays 903. Threshold 760 stays reached.

## 3.2.2: 2026-11-19, Red-belt decisions

Decisions by Connor. Data only, no rule change, so the patch version moves 3.2.1 → 3.2.2. No LDS moved. Top 15 stays 903.

- Bramah (`c640fe2c`) recoded from pump to 7 sliders. Source: Matt Blaze, "Bramah Locks" (2003), https://www.mattblaze.org/photos/misc/bramah/ ("The current design uses seven sliders"). Still UNSCORED: Blaze says a false notch is "usually also present", and "usually" is not a stated shape.
- S&G 4440 split. `2ff8a738` is the series, UNSCORED (no series count). `2ff8a738-specimen` is the one picked lock: 5 serrated guard levers + 6 serrated renter levers. UNSCORED: no false gate is stated for the specimen, and serrated is not a lever rank.
- Mauer Praetor B (`169b80e3`): both counts recorded (snapshot "10 levers"; v2.3-era LPU extract "11 lever"). Still UNSCORED.
- Picard Vigie / Héraclès Périclès (`9c5f4539`): both counts recorded (LPU "7 pins"; dealer "pompe 6 ailettes"). Still UNSCORED.
- Recorded, no data change: Kromer Novum stays UNSCORED (control lever not an R17 blocker). Fichet 450 2–3 mastered stays levers. Hori Trident spool version stays UNSCORED.
- Red is 76 rows: 8 SCORED, 1 SCORED_RANGE, 67 UNSCORED.

## 3.2.1: 2026-11-19, Red-belt data

No rule change.

- MIWA LS7 (`814c5368`) UNSCORED → 28 provisional. Catalogue: 7 tumblers and a false-gate groove. `lpu_only` no.
- ASSA 600 (`29ab2852`) stays 21. `lpu_only` yes → no. A gut states six chambers, gin drivers, and matched countermilling.
- MIWA E6 / 83EC split. `9094ca58` is E6. `9094ca58-83ec` is 83EC. Both stay UNSCORED. The catalogue gives 6 and 4 key dimples. The magnet count is not stated.
- Top 15 stays 903.

## 3.2.0: 2026-11-19, rotating finger pins

Approved by Connor. A rule change, so the minor version moves 3.1.0 → 3.2.0.

1. **R27.** A rotating finger pin is a slider, same as Twin v10's non-rotating finger pins, and a score that uses the rule is provisional. A false gate is rank 6. If the gate shape or any other input is missing, the lock stays UNSCORED. None of the Black rotating-finger rows had every other input, so no new score. Twin v10 stays 55.
2. **Disklock split (data).** `1a7a23d4` is Abloy Disklock Pro only and stays 56. `1a7a23d4-novel` is Abloy Novel, UNSCORED: Lockwiki says 11 or 9 discs, and a gallery image is a 6-disc Novel.
3. **Western Electric 30C note (data).** `data/blackbelt_part_counts.csv` now says the score is 52. It used to say 53.
4. **Recorded, not applied as scores.** MIWA PR stays UNSCORED (a video title is not a source). Kromer Protector paired wafers stay UNSCORED. Anti-picking pins stay unranked. Stealth Key SK1/SK2, BiLock Exclusive, WEST 941, and Opnus Memolis stay UNSCORED.

No earlier LDS moved. Top 15 stays 903. Grandmaster threshold 760 stays reached.

## Unreleased

- Docs only: added `archive/v2.3-research/`, the historical v2.3-era author research (worksheets, censuses, lock lists). Not current rules. No score changes.
- Research: `research/v31_retest.md` retests those v2.3 claims against the v3.1 scores. No score changes. `src/retest_v31.py` regenerates the report.
- Black-belt audit: `research/audit_black.md`. No score changed in the first pass. Western Electric 30C `lpu_only` cleared because the Blaze teardown already states n, the false gate, and the lever-freeze.
- Black deep search of the 37 locks with no part count. MIWA LB scores 51 (13 sliders, false-gate groove). MIWA WR scores 78 provisional (2 rows of 8 sprung sliders). Top 15 goes from 862 to 903. No other score moved.

## 3.1.0: 2026-11-18, four rule decisions

No hand-edited scores. `python3 src/olrs.py` regenerated both CSVs. Decisions are dated 2026-11-18 in `OPEN_QUESTIONS.md`.

1. **Sprung sliders, provisional.** Ranked by gate shape. A false gate is rank 6. Rows that use the rule have `provisional=yes`. Trap at rank 6 stays unapplied, and is named provisional in `RULES.md` for the same flag when a later decision uses it.
2. **NATO Mersey 14 bolt lock is a ×4 blocker.** The reference check changed from 72 to 82. `--check` prints that note.
3. **Bounded ranges.** Both ends are scored. `LDS` is the lower score. Status is `SCORED_RANGE`. Open-ended ranges stay UNSCORED. Mastered parts come off the first row, then the next, and each row stays at least 1.
4. **LPU last.** An LPU page is used only when no manufacturer, patent, teardown, or wiki states that input. `lpu_only=yes` on the input and on any score that depends on one.

8-slider BiLock entries have no sourced row split, so they are one row. 12-slider BiLock and EVVA Dual use the sourced 2 × 6 sidebar split.

| LPU id | Lock | Old | New |
|---|---|---|---|
| f29a212f | NATO Mersey 14 | 72 | 82 |
| ab1e901f | BiLock 12, 0 mastered | UNSCORED | 62 provisional |
| 533c7408 | EVVA Dual, 0 mastered | UNSCORED | 62 provisional |
| 735439dd | Abloy Protec | UNSCORED | 58–68 |
| e3058619 | BiLock 12, 1–2 mastered | UNSCORED | 54–58 provisional |
| 1e197456 | EVVA Dual, 1–4 mastered | UNSCORED | 44–58 provisional |
| 5b60be8a | BiLock 12, 3–4 mastered | UNSCORED | 44–49 provisional |
| fc627b17 | Abloy Exec | UNSCORED | 38–46 |
| 2ae6a691 | Abloy Sentry | UNSCORED | 38–46 |
| 9ed006d4 | BiLock 12, 5–6 mastered | UNSCORED | 32–37 provisional |
| 0b1a28ce | BiLock 8, 0–2 mastered | UNSCORED | 24–31 provisional |
| f70b9b33 | BiLock 12, 7–8 mastered | UNSCORED | 24–28 provisional |
| da09d849 | Abloy Classic | 38 | 22–46 (manufacturer 5 to 11; the check value 9 is formula-check only) |
| dbc1279d | An Jia Bao / HPP / Ming Gao 5–6 disc | UNSCORED | 22–26 (disc floor, rank 6) |
| 1ca633a8 | BiLock 8, 3–4 mastered | UNSCORED | 15–19 provisional |

**Summary 3.1.0:** Black+Red 24 SCORED / 6 SCORED_RANGE / 145 UNSCORED; exact scores at 55+: 9, at 68+: 2. Top 15 SCORED (max 2 per product line) = **862** (≥ 760). Ranges are not in that top 15. Other belts 28 SCORED / 6 SCORED_RANGE / 653 UNSCORED.

Tag the 3.0.0 commit `v3.0.0` and this commit `v3.1.0` after merge.

## 3.0.0: 2026-11-19, audit package of the v3 scores

No score changes. No rule changes. The v3 rules and both score files are the ones dated 2026-11-11.

- `RULES.md` is the numbered spec. Open decisions are marked OPEN there. Disagreements between the README, `src/olrs.py`, and this changelog are written in that file and were not resolved by picking a side.
- `data/inputs.csv` is the input ledger: one row per input per scored lock, and one row naming the missing input for each UNSCORED lock. `archive_url` is an archive.org snapshot when one was available, otherwise `none`.
- `python3 src/olrs.py --verify` rebuilds LDS, bits, status, and blocker from the ledger and diffs them against the score files.
- `.github/workflows/olrs.yml` runs pytest, `--check`, `--verify`, and `src/blockers.py` on pull requests, and fails if regenerating the score CSVs changes them. Python is pinned at 3.12.3.
- `AUDIT.md` is the auditor's procedure. `VERSION` is 3.0.0. `CITATION.cff` names connor-sec.
- The score-correction issue template now asks for `lpu_id`, the input, `rule_id`, the proposed value, and the source.
- A personal email address in `archive/OLRS_framework_v2.md` was replaced with `[redacted]`. Framework v2 and `lds_v22.py` moved to `archive/`.
- Code (`src/`, `tests/`) is MIT. Data and docs are CC BY 4.0. See `LICENSE` and `LICENSE-DATA`. The author should confirm that split.
- `docs/index.html` is a static searchable score table. GitHub Pages is not enabled.

Tag this commit `v3.0.0` after merge. The summary is unchanged from v3: 22 SCORED / 153 UNSCORED; 55+: 7, 68+: 2; top 15 = **808** (≥ 760). Other belts 29 / 658.

## v3: 2026-11-11, approved decisions

The author approved these decisions after the lever and circular-source research:
1. **Sourced inputs replace reference check values.**
   - ASSA Twin 6000 re-based to serrated side pins (check 55 → 40).
   - Fichet 450/484 re-based to 10 wafers in two rows of 5, released together, no fence blocker (check 52 → 57).
   - NATO Mersey false gates re-sourced from Lockwiki. Protec2 n re-sourced from Abloy NZ. Master #5 n re-sourced from masterlock.com.
   - Newly sourced part counts applied where they make a row scorable.
2. **MIWA U9 / PR scored as rotary tumblers** (MIWA catalogue): s = 4, no lever +1. The shape rank must come from a source.
3. **Detector / lever-freeze = blocker ×4**, only where a patent or teardown documents it for that lock.
4. Sprung sliders stay unranked. Grandmaster threshold fixed at **760** (revisable).

| LPU id | Belt | Lock | v2 | v3 | Why |
|---|---|---|---|---|---|
| 4f2ed774 | Black 5 | NATO Mersey (10 lever) | 52 | 62 | bolt-block blocker (Lockwiki) |
| 5a4310d5 | Black 5 | Western Electric 30C | UNSCORED | 52 | 8 levers, false gate, lever-freeze (Matt Blaze teardown) |
| c8694f3a | Black 2 | ASSA Twin v10 | UNSCORED | 55 | 6 pins × 5 false-gated finger pins (Lockwiki) |
| 104776ef | Black 2 | ASSA Twin 6000 (gin) | 55 | 40 | serrated side pins |
| 55053299 | Black 1 | ASSA Twin Exclusive / 6000 | 55 | 40 | serrated side pins |
| 340154fa | Black 2 | Fichet 450/484, 0 mastered | 52 | 57 | 2 × 5 wafers |
| 4abcb403 | Black 1 | Fichet 450/484, 1 mastered | 47 | 53 | 4 × 5 wafers |
| 72215ba4 | Black 1 | Chubb "Definitive" (5 lever) | 26 | 36 | detector blocker |
| d1272b9f | Black 2 | MIWA U9 (9) | 47 | 35 | rotary tumblers, s = 4 |
| 71c7270b | Black 1 | MIWA U9 (8) | 42 | 31 | rotary tumblers, s = 4 |

Text or source changes only: Mersey 14, Protec2, Master #5, BiLock (counts now from Lockwiki), EVVA MCS, MIWA PR.
Other belts: no score changes.

**Summary v3:** 22 SCORED / 153 UNSCORED; 55+: 7, 68+: 2; top 15 = **808** (≥ 760). Other belts 29 / 658.

## v2: 2026-11-10, inputs from the author's own OLRS files

The author's framework files were compared with v1. Only inputs that were sourced and consistent with the v1 rules were adopted. Conflicts were listed, not adopted:
- BiLock sprung sliders
- trap = rank 6
- the broader keyway rule
- the ban on LPU as a source
- picks within LPU ranges (Kaba Penta 17, Quattro 21, Kaba 8 10, Kaba Micro 6)

| LPU id | Belt | Lock | v1 | v2 | Source |
|---|---|---|---|---|---|
| f7452b9f | Black 1 | EVVA 3KS / 3KS+ | UNSCORED | 62 | worksheet: 2 banks × 6 sliders, false gate (later confirmed by Lockwiki) |
| ef4e0295 | Red | ASSA 700 / Ruko 700 (gin, matched sleeve) | UNSCORED | 24 | worksheet: 7 pin, gin + countermilling |
| 85d93eb1 | Blue | ABUS C73 / C83 / C90 (new pinning) | UNSCORED | 13 | lds_v22 catalogue: 5 pin, T-pin |
| fb5a9eb7 | Blue | PACLOCK 90A Pro | UNSCORED | 14 | lds_v22: 7 pin spool |
| 2ae1e0b8 | Green | American Lock 1100 | UNSCORED | 8 | lds_v22: 6 pin serrated |
| 8ad36e8a | Green | PACLOCK 90A | UNSCORED | 12 | lds_v22: 6 pin spool |
| c7d2eca1 | Yellow | ABUS 55/30 | UNSCORED | 2 | lds_v22: 4 pin standard |

Also: the Fichet 450 citations gained the worksheet as a second source (superseded in v3). Kaba Penta, Kaba 8 and BiLock got notes recording the worksheet values.

**Summary v2:** 20 SCORED / 155 UNSCORED; 55+: 6, 68+: 2; top 15 = 799. Other belts 29 / 658.

## v1: 2026-11-10, first full scoring

- Implemented the LDS formula from the OLRS task spec. All 8 reference checks reproduce exactly.
- Scored every Black and Red belt entry on lpubelts.com from LPU page text plus published sources. Other belts went to a separate file.
- Web-sourced inputs:
  - Abloy Protec2 n = 11 (Abloy NZ)
  - Disklock / Disklock Pro n = 11 (TOOOL)
  - DOM Diamant n = 10 (DOM "active locking elements")
  - Twin 6000, Fichet 450, NATO Mersey, MIWA U9 and the Chubb levers
- Fixes during v1: LPU "no mastered" read as 0; "many" removed from the range detector.

**Summary v1:** 18 SCORED / 157 UNSCORED; 55+: 5, 68+: 2; top 15 = 774. Other belts 24 / 663.
