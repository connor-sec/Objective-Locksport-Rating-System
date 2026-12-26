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

## TOOOL collection note

TOOOL is the natural host for the log and the bench, and nothing here has been started with them.

- A meetup is enough for the pilot: one bench set, a visible timer, and the attempt row in section 1 filled before the lock is handed on. Failures are the point of the sheet.
- Picker ids stay pseudonymous. Do not collect legal names, email addresses, or Discord handles in the log.
- The anchor locks (Yale 5-lever, a BS 3621 5-lever, Chubb Definitive if one can be borrowed, plus one Yellow, Blue, Brown, and Black 1) are what put different pickers on one scale. Without those anchors the LDS correlation cannot be re-estimated.
- Publish the rows. The credibility gap is the missing failures, not another fit to the public success list (Spearman 0.16, interval crossing zero).
