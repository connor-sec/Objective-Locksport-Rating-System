# Minimal data-collection design (proposal; nothing launched)

## Why
Public LPU data has successes only, no attempt/failure records, no time-to-open and no picker belt at the time. A difficulty model needs
attempts that can fail, with time, by pickers of known skill.

## 1. Attempt-log form (one row per attempt session)
Required: attempt_id; picker_id (pseudonymous, stable); picker_belt_at_attempt; months_picking; lock LPU id; specimen_id (who owns it /
serial); pinning_verified (gutted? y/n, mastered elements count if known); key_bitting_code if known; prior_opens_of_this_model (0,1,2-5,6+);
prior_opens_of_this_specimen; tools (pick type, tension type and position); method (SPP / rake / dial / decode / impression);
session_start (ISO time); active_minutes; outcome (opened / not opened / stopped: damaged / stopped: gave up); time_to_open_min
(blank if not opened); video_url (optional for logs, required for bench).
Optional: false sets seen, oversets, tension changes, notes.
Rule: log every session, including failures; never edit after the fact.

## 2. Bench protocol (the anchor dataset)
- Specimens: new, same batch, bitting recorded, re-pinned to a fixed code after each open; one specimen set mailed between pickers or
  used at meetups.
- Lever pilot set: Yale 5-lever sashlock, Chubb 110/3G114, Chubb Definitive (if obtainable), Fichet 450 (0 mastered),
  NATO Mersey 10 and 14 (rare; borrow), plus 4 anchor locks spanning belts (one each roughly Yellow, Blue, Brown, Black 1)
  to place pickers on one skill scale.
- Each picker: anchors first (random order), then target locks in random order. Time cap 45 active minutes per attempt, up to 2 attempts
  per lock on different days; not opened by the cap = right-censored.
- Record on video with a visible timer.
- Pickers: at least 3 skill strata (below Purple, Purple-Red, Black), recruited by belt; ideally the same pickers do all locks.

## 3. Model to fit
Time-to-open survival model (log-normal accelerated failure time, censored at the cap):
log T_ij = d_j - s_i + e_ij, picker skill s_i, lock difficulty d_j, plus a learning term for prior opens of the model.
Equivalent IRT view: P(open within cap) = logistic(s_i - d_j). LDS enters as prior d_j ~ N(a + b*LDS_j, tau^2), with a, b, tau fit from the data,
so the data can show where LDS is wrong.

## 4. Sample size (estimate)
- Assume between-picker sd of log time ~ 1.0 and within-picker residual sd ~ 0.7 (typical for skill tasks; to be checked in the pilot).
- To tell two locks apart when one takes 1.65x longer (0.5 log units), paired within pickers, 80% power, alpha 0.05:
  n = ((1.96 + 0.84) * 0.7 / 0.5)^2 = 15 pickers who attempt both locks.
- To place one lock to within about 1.35x (+-0.3 log units, 95%): about 40-45 attempts on that lock.
- Pilot: 15-20 pickers x 10 locks (6 lever + 4 anchors) x up to 2 attempts = about 300-400 attempts, about 150-250 picker-hours.
- Ranking all ~1,100 LPU entries this way is not realistic; use the bench data to calibrate the LDS, then use logs (section 1)
  to move individual locks.

## 5. BT-3: are two sidebar rows independent?

Added 2026-12-26, before any data. It follows BT-1 and BT-2 in `user-files/OLRS_bench_tests.md`. The decision rule below is fixed now and
is not changed after a lock has been picked. The main bench study does not answer this question: its targets are lever locks and the
Fichet 450, and its log does not record whether one row stays set.

**Question.** When a lock has two rows, each with its own sidebar, can a picker finish one row and have it stay set while doing the other?
"Each row has its own sidebar" does not answer this. Until it is answered, the scorer multiplies the rows (R9).

**What the formula predicts.** R is the time for the full lock divided by the time for the two rows picked alone, added together.
The R column assumes time is proportional to P, which is itself untested.

| How rows combine | Two rows of 4: LDS (R) | Two rows of 6: LDS (R) |
|---|---|---|
| Effort adds, P = P_row1 + P_row2 (fully independent) | 20 (1) | 29 (1) |
| One merged row, n added (the first README) | 31 (4.8) | 47 (13) |
| Effort multiplies (today) | 45 (33) | 62 (104) |

**Locks.** At least one from each maker, no mastered parts, false gates confirmed by gutting. Only locks the tester owns or has permission to use.

- ASSA Desmo, 8 sliders. Two rows of 4, no springs.
- BiLock, 8 or 12 pins. Two rows of 4 or 6, sprung. Use the FG. If only an NG is available, take its moving element out of play in every
  configuration. An 8 pin lock also confirms the 4 per row that 3.3.7 derives. Photograph the plug and key.

**Configurations.** Each picker does all three on each lock, in random order.

- **A.** Row 1 only. Row 2 is emptied and its sidebar stays in.
- **B.** Row 2 only. Row 1 is emptied and its sidebar stays in.
- **C.** The full lock.

Before any timing, empty both rows and confirm the plug turns freely. If an empty row's sidebar still blocks the plug, take that sidebar out
for A and B. Re-pin to a new code between configurations, so an earlier open does not give away the next one. Same tools throughout.

**Record.** The section 1 attempt row, plus: configuration; time to open; and in C, the number of times a finished row lost at least one
part while the other row was being picked. The picker calls out "row set" and "row lost" on video. Cap each attempt at 45 active minutes.

**Result.** R = T_C / (T_A + T_B) for each picker and lock. Average log R over pickers, with a 95% interval. If C is not opened by the
cap, R is a lower limit and is treated as right-censored. If A or B is not opened by the cap, there is no R for that picker. Report how often.

**Decision rule, fixed in advance.** The cutoff is R = 2: the full lock takes twice as long as its two rows picked separately.

| Result | Reading | Model |
|---|---|---|
| Both locks: the whole interval is below 2 | The rows are independent | Propose P = P_row1 + P_row2 for these locks. This is a rule change and a minor version. |
| Both locks: the whole interval is above 2 | The rows interfere with each other | R9 stands. Multiplying stays. |
| The locks disagree | It belongs to the product, not to two-sidebar locks in general | Decide per lock, with the result cited. |
| Either interval includes 2 | Not settled | R9 stands. Add pickers. Do not report a verdict. |

An interval above 2 does not say whether multiplying or one merged row is the better model. Telling those apart needs time to be
proportional to P. That is left to the fit in section 3. The count of lost rows helps explain a result. It does not decide one.

**Sample size (estimate).** With the section 4 residual sd of 0.7, the sd of log R is about 0.86. Telling R = 1 from R = 2 at 80% power
takes about 13 pickers who finish all three configurations on a lock. The pilot should check that sd.

**Cost of each outcome, stated in advance.** If the rows are independent, BiLock 12 unmastered goes 62 → 29 and leaves the top 15, and its
reference check has to be re-based. BiLock 8 with none mastered goes 45 → 20, and ASSA Desmo 8 goes 45 → 20. If they interfere, nothing moves.

**Scope.** The answer covers BiLock and ASSA Desmo. It is not copied to EVVA 3KS, EVVA Dual, MIWA WR, Fichet 450, or locks that pair a pin row
with a sidebar row, such as ASSA Twin v10. Each of those needs its own test or a source.

Publish the result either way.

## TOOOL collection note

TOOOL is the natural host for the log and the bench, and nothing here has been started with them.

- A meetup is enough for the pilot: one bench set, a visible timer, and the attempt row in section 1 filled before the lock is handed on. Failures are the point of the sheet.
- Picker ids stay pseudonymous. Do not collect legal names, email addresses, or Discord handles in the log.
- The anchor locks (Yale 5-lever, a BS 3621 5-lever, Chubb Definitive if one can be borrowed, plus one Yellow, Blue, Brown, and Black 1) are what put different pickers on one scale. Without those anchors the LDS correlation cannot be re-estimated.
- Publish the rows. The credibility gap is the missing failures, not another fit to the public success list (Spearman 0.16, interval crossing zero).
