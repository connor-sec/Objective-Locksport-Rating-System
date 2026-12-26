# OLRS: Objective Locksport Rating System

OLRS gives a lock a **Lock Difficulty Score (LDS, 0–100)**. The score is computed from the lock's published construction: part counts, part shapes, rows and blockers. Taste and votes are not inputs. Every input has to cite a source. If an input has no source, the lock stays **UNSCORED** and the missing input is named. Nothing is estimated.

> **In development. Not sponsored.** OLRS is a work in progress, and no company or organization sponsors it.
>
> **Status: provisional.** The LDS is a hypothesis to be tested, not a standard.
> On the public LPU evidence that exists, the correlation between the fitted difficulty and the LDS is **0.16** over 36 locks, and the 95% interval **−0.03 to 0.37** crosses zero (`research/empirical/results.md`). That check does not support the score.
> The bench study in `research/empirical/data_collection_design.md` is the main step from here to a credible number. Treat every score as a draft and challenge it.

Current version: **3.3.7** (data). 3.3.0 ranks a mushroom pin with a spool, at rank 3. When a source states how many pins of each rank are in one row, R29 uses one s and f_eff = sum(n_i × f_i) / A, then the usual row formula with n = A − mastered. A one-type row is unchanged. 3.3.6 scores seven White Master locks at LDS 2. 3.3.7 enters the 8-slider BiLock as two rows of 4. History is in `CHANGELOG.md`. Open decisions that remain are in `OPEN_QUESTIONS.md`. The rules are in `RULES.md`.

## Current numbers (v3)

| | |
|---|---|
| Black + Red belt locks (175 LPU entries, 178 score rows after the Disklock, E6, and S&G splits) | **25 SCORED / 6 SCORED_RANGE / 147 UNSCORED** |
| SCORED at LDS 55+ / 68+ | **10 / 3** (exact scores only; a range is not in this count) |
| Sum of top 15 SCORED (max 2 per product line) | **903** |
| Grandmaster threshold | **760** (fixed, revisable). Reached. |
| Other belts (698 entries) | **47 SCORED / 6 SCORED_RANGE / 645 UNSCORED** |

The top 15 exact scores are NATO Mersey 14 (82), MIWA WR (78), Abloy Protec2 (68), NATO Mersey 10 (62), BiLock 12 unmastered (62), EVVA Dual 0-mastered (62), EVVA 3KS (62), Fichet 450 0-mastered (57), Abloy Disklock Pro (56), ASSA Twin v10 (55), Fichet 450 1-mastered (53), Western Electric 30C (52), Tann 10-lever (52), MIWA LB (51), ASSA dp2400 (51).

## Repository layout

| Path | What |
|---|---|
| `RULES.md` | Canonical spec. Numbered rules (R1, R2, …). This README gives only the short version. |
| `AUDIT.md` | How to check a row, what counts as a source, how to file a dispute, how versions work. |
| `src/olrs.py` | The scorer: formula, reference checks, LPU-tag reader, sourced overrides, CSV writer, `--verify`. Standard library only. |
| `data/olrs_scores.csv`, `data/olrs_scores_other_belts.csv` | Current scores (v3). One row per LPU entry, with sources. |
| `data/inputs.csv` | One ledger row per input per scored lock, and one row naming the missing input for each UNSCORED lock. |
| `data/blackbelt_part_counts.csv` | Sourced part counts for Black-belt locks (inputs research). |
| `data/history/` | v1 and v2 score files. |
| `data/lpu_snapshot.json` | Trimmed LPU belt-explorer data the scorer reads (see `data/README.md`). |
| `research/` | Lever research, sprung-slider sources, source index, empirical study (pre-registration, results, design). |
| `user-files/` | The author's original OLRS framework documents and scripts. |
| `index.html` | Web page: "What's my level?" and "Look up a lock". It reads the files in `data/` directly. See "Run the web page locally". |
| `ROADMAP.md` | What is being built, what is next, and what is waiting on testing. |
| `VERSION`, `CITATION.cff` | 3.3.7. Author connor-sec. |
| `LICENSE`, `LICENSE-DATA` | MIT for `src/` and `tests/`. CC BY 4.0 for data and docs. |

Run it:

```
python3 src/olrs.py --check    # reference checks only
python3 src/olrs.py --verify   # rebuild scores from data/inputs.csv and diff
python3 src/olrs.py            # rescore and rewrite data/olrs_scores*.csv
```

## Run the web page locally

The page estimates your level from the locks you have picked and looks up any lock. It is not hosted anywhere yet.

```
git clone https://github.com/connor-sec/Objective-Locksport-Rating-System
cd Objective-Locksport-Rating-System
python3 -m http.server
```

Then open <http://localhost:8000>. On Windows, use `python` if `python3` is not found. Opening `index.html` by double-clicking does not work, because the browser blocks the page from reading the score files.

## How a score is calculated

For each row of parts:

- **n** is the active parts, minus mastered parts.
- **s** is the positions per part, for example 6 for a pin or a disc, 5 for a lever, and 4 for a slider.
- **f** is how much feedback the part's shape gives. 1 is full feedback and 0 is none.

```
q = (1 + f) / 2
c = s^(1 − f) × (log2 s)^f
P = c × (1 − q^n) / (q^n × (1 − q))
P = c × n    (used instead when f = 1)

P_total = every row's P multiplied together, then × 4 if there is a blocker
LDS = round(100 × (log2(P_total) − 3) / 20), kept within 0 to 100
```

| Rank | Shape | f |
|---|---|---|
| 1 | Standard | 1.000 |
| 2 | Serrated | 0.833 |
| 3 | Spool, mushroom | 0.667 |
| 4 | T-pin, T-spool | 0.500 |
| 5 | Barrel or gin with matched countermilling | 0.333 |
| 6 | False gate | 0.167 |
| 7 | Magnetic, or reached by an adjustment | 0 |

**Example, Abloy Protec2:** 11 discs, s = 6, rank 7 so f = 0, with a blocker. P_total = 6 × 4,094 × 4 = 98,256, so the LDS is 68.

**What is assumed, not measured:** the f values, the × 4 for a blocker, and multiplying rows together. The bench study is meant to test them.

[`RULES.md`](RULES.md) is the full spec: the whole s table, the adjustments, mixed pin rows, and when a lock stays UNSCORED. If this section and `RULES.md` differ, `RULES.md` is correct. Open decisions are marked OPEN there. How to audit a row is in [`AUDIT.md`](AUDIT.md).

Sprung sliders are ranked by gate shape, and that rule is **provisional**. See below.

## Reference checks

The formula reproduces all of these exactly (`python3 src/olrs.py --check`).

| Check | Inputs (v3) | v1 value | **v3 value** |
|---|---|---|---|
| Master Lock #5 | 4 pin, standard. n=4 is the manufacturer page. "Standard" is LockEpedia, not the check example. | 2 | **2** |
| Abloy Classic | 9 disc, false gate. **Formula check only.** Abloy and Lockwiki say 5 to 11 discs, not 9. | 38 | **38** |
| Kaba Penta | 17 dimple, rank 4. **Formula check only.** No scored row uses 17. | 39 | **39** |
| Fichet 450 | v1: 8 lever r7 + blocker → v3: **2 × 5 wafers, false gate, released together, no blocker** | 52 | **57** |
| 6 pin r5 × 5 slider r2 | Arithmetic only. **Not the Twin 6000 score.** 3.2.3 leaves those rows UNSCORED: serrations are not a slider rank. | 55 | **40** |
| BiLock 12 unmastered | 2 × 6 slider false gate. Lockwiki and *Beating the BiLock* state this geometry. The lock is scored **62**, `provisional=yes`. | 62 | **62** |
| Abloy Protec2 | 11 disc r7 + blocker | 68 | **68** |
| NATO Mersey 14 | 14 lever r7 + bolt-lock blocker. **3.1.0 changed the expected value from 72 to 82.** | 72 | **82** |

Why the two changed:
- **Twin 6000:** Lockwiki says the side pins are serrated above and below the true gate. 3.2.3 does not rank serrations as sliders, so the lock is UNSCORED. The 40 is only the arithmetic of a rank-2 slider row.
- **Fichet 450:** Lockwiki *Fichet 480* and protectvol.online.fr say 10 wafers, 5 per side, each side with its own sidebar. Neither describes a fence blocker.

## Sprung sliders (provisional, applied in 3.1.0)

Datagram & Jon King, *Beating the BiLock* (2010–11), https://www.lockpickingforensics.com/articles/bilock.pdf:
- Each BiLock chamber holds "a single spring-biased pin".
- In its destructive-attack section: "When torque is applied the pins will bind in the same way that they do during lockpicking."
- False gates sit two depths from the true gate.
- Only the 1 and 2 pins resist strongly, because 3 and 4 "engage the true gate before the false gate unless the pin is substantially over-lifted".

LPU's Path to Black (Dynamic) says the same in practice: BiLock sliders "are sprung and work like normal pins… will bind up… you need to scrub the pins".

**Applied in 3.1.0, and marked provisional.** A sprung slider takes the rank of its gate. A false gate is rank 6. BiLock 12 unmastered and EVVA Dual 0-mastered score 62. Those rows have `provisional=yes` until the bench test of whether the spring removes feedback or only changes it. Sources are in `research/sprung_sliders.md`. Trap at rank 6 is also provisional and is not applied.

## How to give feedback

- **Open an issue.** There are three templates: *Score correction* (one lock, one input, one source), *Formula proposal*, and *New source*.
- A score correction **must cite a source**: a manufacturer document, a patent, or a teardown URL with a timestamp or page. "Feels harder" is welcome as a comment but cannot change a score.
- A formula proposal **must state its effect on the 8 reference checks** and on a few named locks. Run `python3 src/olrs.py --check` before and after.
- Open questions are in `OPEN_QUESTIONS.md`, and are a good place to start.
- For the full process, see `CONTRIBUTING.md`.
