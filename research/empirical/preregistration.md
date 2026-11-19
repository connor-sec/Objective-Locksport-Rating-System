# OLRS empirical difficulty: pre-registration
Written 2026-11-11 00:35 EST (America/New_York), BEFORE fitting any model or computing any correlation.
What had been seen at the time of writing: only the field lists and record counts of the LPU files (no per-lock tallies, no orderings).

## Data
- Primary: LPU `allUnclaimedEvidence.json` (GitHub Lockpickers-United/lpu-belt-explorer, apps/api/src/data/; also served at
  assets.lpubelts.com/data/deprecated/unclaimedEvidence.json). One row = one recorded pick: picker tab name, LPU lock id,
  date, video URL. Successes only: there are no failure / attempt records.
- Lock metadata: LPU `data.json` (belt). LDS: /workspace/olrs/olrs_scores.csv + olrs_scores_other_belts.csv (v3), SCORED rows only.

## Inclusion rules (fixed in advance)
1. Keep rows whose lock id is in data.json and that have a parseable date. Drop modifier "Non-Picking Defeat".
2. One record per (picker, lock): keep the earliest date.
3. Keep pickers with >= 5 distinct locks.
4. Bulk-entry guard: a (picker, date) with >= 5 records is treated as a backfill date. Main analysis keeps them but they only
   produce comparisons with other dates (same-date pairs are always dropped). Sensitivity analysis drops them entirely.

## Outcome proxy (stated explicitly)
No failure data exists, so "difficulty" is inferred from ORDER within a picker:
if picker p recorded lock A on an earlier date than lock B, that counts as one paired comparison where B "beat" p longer than A
(B harder). Same-date pairs are ignored. This is a Bradley-Terry model on within-picker order (equivalently a Plackett-Luce
ordering of each picker's successes). It assumes pickers attempt locks roughly in order of difficulty as their skill grows;
acquisition order, recording delays and choosing to record only hard picks all violate this (see limitations).

## Model
- Bradley-Terry: P(B harder than A) = logistic(d_B - d_A). Fit by penalised maximum likelihood, ridge penalty lambda = 0.1 * sum d^2
  (prior d ~ N(0, 10), weak), locks with >= 10 comparisons reported.
- Uncertainty: bootstrap over pickers (resample pickers with replacement), 200 replicates; 95% percentile intervals.
- LDS-prior variant (for prediction only, not for the correlation test): d_j ~ N(beta * z(LDS_j), 1) for LDS-scored locks,
  N(0, 1) otherwise; beta chosen on the training split.

## Hypotheses and tests
- H1 (main): Spearman rank correlation between empirical difficulty d (no LDS prior) and LDS, over locks that are LDS-SCORED
  and have >= 10 comparisons, is positive. Report rho with a picker-bootstrap 95% CI. Supported if CI lower bound > 0.
  Expected size: rho around 0.3-0.6.
- H2 (secondary): Spearman(d, LPU belt ordinal) > 0 (sanity check that order carries difficulty signal). Same test.
- H3 (lever separation): the empirical model ranks the Yale 5-lever sashlock below each of Chubb "Definitive", Fichet 450
  and NATO Mersey. "Separates" = the bootstrap probability that d(Yale) < d(other) is >= 0.95. If a lock has < 10 comparisons,
  report "insufficient data" for that pair instead of a result.
- H4 (held-out prediction): hold out 20% of pickers (random, seed 1). On their within-picker pairs, compare accuracy of
  predicting which lock was recorded later: (a) BT fit on training pickers, (b) LDS alone (higher LDS = later), (c) LPU belt
  alone, (d) BT with LDS prior. Pairs where a predictor ties or lacks the lock are scored 0.5 for that predictor (also report
  accuracy on pairs where all predictors are defined). BT is "useful" if (a) beats 0.5 and beats (b).
- Nothing beyond H1-H4 will be called confirmatory; anything else is exploratory and will be labelled so.
