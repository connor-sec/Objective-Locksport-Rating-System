# OLRS: Objective Locksport Rating System

OLRS gives a lock a **Lock Difficulty Score (LDS, 0–100)**. The score is computed from the lock's published construction: part counts, part shapes, rows and blockers. Taste and votes are not inputs. Every input has to cite a source. If an input has no source, the lock stays **UNSCORED** and the missing input is named. Nothing is estimated.

> **Status: provisional.** The LDS is a hypothesis to be tested, not a standard.
> On the public LPU evidence that exists, the correlation between the fitted difficulty and the LDS is **0.12**, and the 95% interval **−0.08 to 0.34** crosses zero (`research/empirical/results.md`). That check does not support the score.
> The bench study in `research/empirical/data_collection_design.md` is the main step from here to a credible number. Treat every score as a draft and challenge it.

Current version: **3.0.0** (2026-11-19), the audit package of the v3 rules. The scores are the v3 scores of 2026-11-11. No score and no rule changed in this package. History is in `CHANGELOG.md` and open decisions are in `OPEN_QUESTIONS.md`. The rules themselves are in `RULES.md`.

## Current numbers (v3)

| | |
|---|---|
| Black + Red belt locks (175 LPU entries) | **22 SCORED / 153 UNSCORED** |
| SCORED at LDS 55+ / 68+ | **7 / 2** |
| Sum of top 15 SCORED (max 2 per product line) | **808** |
| Grandmaster threshold | **760** (fixed for now, revisable). Reached. |
| Other belts (687 entries) | **29 SCORED / 658 UNSCORED** |

The top 15 are NATO Mersey 14 (72), Abloy Protec2 (68), NATO Mersey 10 (62), EVVA 3KS (62), Fichet 450 0-mastered (57), Abloy Disklock Pro (56), ASSA Twin v10 (55), Fichet 450 1-mastered (53), Western Electric 30C (52), Tann 10-lever (52), ASSA dp2400 (51), Abloy Disklock (46), DOM Diamant (42), ASSA Twin 6000 ×2 (40, 40).

## Repository layout

| Path | What |
|---|---|
| `RULES.md` | Canonical spec. Numbered rules (R1, R2, …). This README does not restate them. |
| `AUDIT.md` | How to check a row, what counts as a source, how to file a dispute, how versions work. |
| `src/olrs.py` | The scorer: formula, reference checks, LPU-tag reader, sourced overrides, CSV writer, `--verify`. Standard library only. |
| `data/olrs_scores.csv`, `data/olrs_scores_other_belts.csv` | Current scores (v3). One row per LPU entry, with sources. |
| `data/inputs.csv` | One ledger row per input per scored lock, and one row naming the missing input for each UNSCORED lock. |
| `data/blackbelt_part_counts.csv` | Sourced part counts for Black-belt locks (inputs research). |
| `data/history/` | v1 and v2 score files. |
| `data/lpu_snapshot.json` | Trimmed LPU belt-explorer data the scorer reads (see `data/README.md`). |
| `research/` | Lever research, sprung-slider sources, source index, empirical study (pre-registration, results, design). |
| `user-files/` | The author's original OLRS framework documents and scripts. |
| `docs/index.html` | Static searchable score table. Not published with GitHub Pages. |
| `VERSION`, `CITATION.cff` | 3.0.0. Author Connor Haft. |
| `LICENSE`, `LICENSE-DATA` | MIT for `src/` and `tests/`. CC BY 4.0 for data and docs. |

Run it:

```
python3 src/olrs.py --check    # reference checks only
python3 src/olrs.py --verify   # rebuild scores from data/inputs.csv and diff
python3 src/olrs.py            # rescore and rewrite data/olrs_scores*.csv
```

## The rules

Everything that determines a score is in [`RULES.md`](RULES.md): the formula, the s table, the f/rank table, how rows and blockers combine, the v3 adjustments, and the UNSCORED conditions. Open decisions are marked OPEN there. How to audit a row is in [`AUDIT.md`](AUDIT.md).

Sprung sliders are **still unranked**. See the open proposal below.

## Reference checks

The formula reproduces all of these exactly (`python3 src/olrs.py --check`).

| Check | Inputs (v3) | v1 value | **v3 value** |
|---|---|---|---|
| Master Lock #5 | 4 pin, standard. n=4 is the manufacturer page. "Standard" is LockEpedia, not the check example. | 2 | **2** |
| Abloy Classic | 9 disc, false gate. **Formula check only.** Abloy and Lockwiki say 5 to 11 discs, not 9. | 38 | **38** |
| Kaba Penta | 17 dimple, rank 4. **Formula check only.** No scored row uses 17. | 39 | **39** |
| Fichet 450 | v1: 8 lever r7 + blocker → v3: **2 × 5 wafers, false gate, released together, no blocker** | 52 | **57** |
| ASSA Twin 6000 | v1: 6 pin r5 × 5 slider false gate → v3: **6 pin r5 × 5 serrated side pins** | 55 | **40** |
| BiLock 12 unmastered | 2 × 6 slider false gate. Lockwiki and *Beating the BiLock* state this geometry. The lock itself is UNSCORED in 3.0.0 (sprung sliders unranked). The number 62 is the formula on those inputs. | 62 | **62** |
| Abloy Protec2 | 11 disc r7 + blocker | 68 | **68** |
| NATO Mersey 14 | 14 lever r7 | 72 | **72** |

Why the two changed:
- **Twin 6000:** Lockwiki (citing US 4,393,673) says the side pins are serrated above and below the true gate, not false-gated.
- **Fichet 450:** Lockwiki *Fichet 480* and protectvol.online.fr say 10 wafers, 5 per side, each side with its own sidebar. Neither describes a fence blocker.

## Open proposal: rank sprung sliders as false gate

Datagram & Jon King, *Beating the BiLock* (2010–11), https://www.lockpickingforensics.com/articles/bilock.pdf:
- Each BiLock chamber holds "a single spring-biased pin".
- In its destructive-attack section: "When torque is applied the pins will bind in the same way that they do during lockpicking."
- False gates sit two depths from the true gate.
- Only the 1 and 2 pins resist strongly, because 3 and 4 "engage the true gate before the false gate unless the pin is substantially over-lifted".

LPU's Path to Black (Dynamic) says the same in practice: BiLock sliders "are sprung and work like normal pins… will bind up… you need to scrub the pins".

**Proposal:** rank sprung sliders by their gate shape (false gate = rank 6), like other sliders. That would score BiLock 12 unmastered at 62, the existing check value. **Not applied**; it needs a decision. Sources are in `research/sprung_sliders.md`.

## How to give feedback

- **Open an issue.** There are three templates: *Score correction* (one lock, one input, one source), *Formula proposal*, and *New source*.
- A score correction **must cite a source**: a manufacturer document, a patent, or a teardown URL with a timestamp or page. "Feels harder" is welcome as a comment but cannot change a score.
- A formula proposal **must state its effect on the 8 reference checks** and on a few named locks. Run `python3 src/olrs.py --check` before and after.
- Open questions are in `OPEN_QUESTIONS.md`, and are a good place to start.
- For the full process, see `CONTRIBUTING.md`.
