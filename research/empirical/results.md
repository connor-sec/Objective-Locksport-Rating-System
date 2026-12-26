# Results (pre-registered tests H1-H4; see preregistration.md)

## Correction, 2026-12-26

The verdicts do not change. H1 and H2 are still not supported, and H3 still has insufficient data.

| Test | Main | Bulk-days dropped | Verdict |
|---|---|---|---|
| H1 Spearman(d, LDS), 36 LDS-scored locks | 0.16 (95% CI -0.03 to 0.37) | 0.09 (-0.05 to 0.31) | Not supported |
| H2 Spearman(d, LPU belt), 393 locks | 0.03 (-0.03 to 0.14) | 0.02 (-0.07 to 0.12) | Not supported |
| H4 all held-out pairs: BT / LDS / LPU belt / BT+LDS prior | 0.64 / 0.50 / 0.53 / 0.64 | 0.65 / 0.50 / 0.54 / 0.66 | Unchanged |
| H4 on pairs where all predictors defined (282 / 144) | 0.67 / 0.54 / 0.61 / 0.67 | 0.73 / 0.56 / 0.59 / 0.73 | - |

Two things changed. The pick data, the model, the inclusion rules, and the seeds did not.

1. **Ties.** `spearman()` gave tied values different ranks, in an arbitrary order. Tied values now share their average rank (`ranks.py`). On the original scores this alone moves H1 from 0.12 to 0.15 (-0.07 to 0.34).
2. **Scores.** The first run used the first published v3 scores. This run uses the 3.3.6 scores, so 36 locks qualify instead of 32. This moves H1 from 0.15 to 0.16.

This correction was made after the first result was known, so it is not a new pre-registered test. The JSON and CSV files in this folder hold the corrected run. The files from the first run are in commit 443af9d.

Exploratory: LDS against LPU belt on the 36 locks is 0.84. It was 0.79 on 32 locks in the first run. It was not a pre-registered test, and LPU belts are partly opinion, so it does not validate the LDS.

E1-E3 below were not re-run. Their scripts are not in the repo, so whether they had the same tie problem is not known.

## First run, 2026-11-11

This section is kept as published. The correction above replaces its H1, H2, and H4 figures.

Data: allUnclaimedEvidence.json, 81 pickers, 400 lock entries, 132,111 within-picker ordered pairs. Model: Bradley-Terry on entry order,
ridge prior N(0,10), picker bootstrap (200). Files: empirical_difficulty_main.csv, results_main.json; sensitivity (bulk days dropped): *_dropbulk.

| Test | Main | Bulk-days dropped | Verdict |
|---|---|---|---|
| H1 Spearman(d, LDS), 32 LDS-scored locks | 0.12 (95% CI -0.08 to 0.34) | 0.04 (-0.07 to 0.27) | Not supported |
| H2 Spearman(d, LPU belt), 393 locks | 0.02 (-0.04 to 0.14) | 0.01 (-0.07 to 0.13) | Not supported: order carries ~no difficulty signal |
| H3 Yale vs Chubb Def. / Fichet 450 / Mersey | Yale has 0 records | same | Insufficient data |
| H4 held-out pickers (16, 36,198 pairs): BT / LDS / LPU belt / BT+LDS prior | 0.64 / 0.50 / 0.53 / 0.64 | 0.65 / 0.50 / 0.54 / 0.66 | BT predicts order, but see E1 |
| H4 on pairs where all predictors defined (255 / 132) | 0.64 / 0.53 / 0.54 / 0.64 | 0.71 / 0.55 / 0.56 / 0.71 | - |

Exploratory (not pre-registered):
- E1: Spearman(d, lock's median entry month) = 0.71 (287 locks). The order model mostly learns WHEN a lock was logged (newer locks
  are entered later), which is why it predicts held-out order without tracking difficulty.
- E2: median career position at entry vs LPU belt 0.16, vs LDS 0.25 (22 locks): weak.
- E3 (picker_belt_proxy.csv): mean CURRENT belt of a lock's scorecard pickers vs LDS 0.79 (24 locks); vs LPU belt 0.77 (286 locks).
  Strong but circular: belts are earned by picking LPU-ranked locks, so this mostly re-measures the LPU ladder.
- H3 locks: Chubb "Definitive" mortise 1 picker; Mersey 14 3 pickers, Mersey 10 2; Fichet 450 (0 mastered) 10. The model placed the
  Mersey below the Fichet and Chubb, which is an artefact of entry order with 2-3 pickers.
- Deviation noted: the pre-registered ">= 10 comparisons" threshold admits locks with a single picker (68 of 400); their bootstrap CIs
  are too narrow to mean anything. Not changed after seeing results; flagged here.
