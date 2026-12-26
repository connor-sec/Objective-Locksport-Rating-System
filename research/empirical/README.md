# Empirical check of the LDS (2026-11-11)

Question: do real picking outcomes support the LDS ranking?

- `preregistration.md`: the hypotheses H1–H4, fixed before fitting.
- `data_audit.md`: what public picker-vs-lock data exists. Successes only; no failures; no time-to-open.
- `results.md`: results. Short version: the only usable data (LPU unclaimed-scorecard evidence, 6,869 picks by 88 pickers) carries no difficulty signal in pick order. ρ with LDS = 0.16 (CI −0.03 to 0.37); ρ with LPU belt = 0.03. These are the corrected figures of 2026-12-26. The first run gave 0.12 and 0.02. The order model mainly tracks when locks were logged. The Yale 5-lever sashlock has no records.
- `data_collection_design.md`: the proposed attempt-log form and bench study (about 15–20 pickers, 10 locks, 300–400 attempts).
- `bt.py`, `analyze.py`, `ranks.py`: Bradley-Terry on within-picker order, picker bootstrap, and the rank correlation. Outputs: `empirical_difficulty_*.csv`, `results_*.json`. `picker_belt_proxy.csv` is an exploratory (circular) proxy.

To re-run, download the evidence file (2.9 MB, contains public picker handles, so not included here) to `raw/allUnclaimedEvidence.json`:
`https://raw.githubusercontent.com/Lockpickers-United/lpu-belt-explorer/main/apps/api/src/data/allUnclaimedEvidence.json`
(the analysis used the version at commit 3b3f8bf, 2026-11-10). Then run `cd research/empirical && python3 analyze.py` (about 30 s; add `--drop-bulk` for the sensitivity run). The scripts read `data/lpu_snapshot.json` and `data/olrs_scores*.csv` from the repo root.
