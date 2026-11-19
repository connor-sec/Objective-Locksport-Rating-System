# Results (pre-registered tests H1-H4; see preregistration.md)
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
