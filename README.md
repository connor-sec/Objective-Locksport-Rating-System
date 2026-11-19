# OLRS: Objective Locksport Rating System

OLRS gives a lock a **Lock Difficulty Score (LDS, 0–100)**. The score is computed from the lock's published construction: part counts, part shapes, rows and blockers. Taste and votes are not inputs. Every input has to cite a source. If an input has no source, the lock stays **UNSCORED** and the missing input is named. Nothing is estimated.

> **Status: provisional.** The LDS is a hypothesis to be tested, not a standard. It has not yet been validated against real picking outcomes.
> The first empirical check found no usable public outcome data (see `research/empirical/`). A bench study is proposed.
> Treat every number here as a draft and challenge it.

Current version: **v3 (2026-11-11)**. History is in `CHANGELOG.md` and open decisions are in `OPEN_QUESTIONS.md`.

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
| `src/olrs.py` | The whole scorer in one file: formula, reference checks, LPU-tag reader, sourced overrides, CSV writer. Standard library only. |
| `data/olrs_scores.csv`, `data/olrs_scores_other_belts.csv` | Current scores (v3). One row per LPU entry, with sources. |
| `data/blackbelt_part_counts.csv` | Sourced part counts for Black-belt locks (inputs research). |
| `data/history/` | v1 and v2 score files. |
| `data/lpu_snapshot.json` | Trimmed LPU belt-explorer data the scorer reads (see `data/README.md`). |
| `research/` | Lever research, sprung-slider sources, source index, empirical study (pre-registration, results, design). |
| `user-files/` | The author's original OLRS framework documents and scripts. |

Run it:

```
python3 src/olrs.py --check   # reference checks only
python3 src/olrs.py           # rescore and rewrite data/olrs_scores*.csv
```

## The LDS formula (as currently applied)

For each **row** of locking parts:

- **n**: active parts in the row minus mastered parts (minimum 1).
- **s**: positions per part, from the table below. A table value can be overridden only by a cited manufacturer figure.

  | pin | dimple | lever | disc | slider | wafer | pump | magnetic | rotary tumbler (MIWA) |
  |---|---|---|---|---|---|---|---|---|
  | 6 | 5 | 5 | 6 | 4 | 5 | 4 | 2 | 4 (MIWA catalogue, manufacturer figure) |

- **Shape rank** (worst sourced shape in the row) gives the feedback factor **f**:

  | rank | shape | f |
  |---|---|---|
  | 1 | standard | 1.000 |
  | 2 | serrated | 0.833 |
  | 3 | spool | 0.667 |
  | 4 | T-pin / T-spool | 0.500 |
  | 5 | barrel or gin drivers **with** matched countermilling | 0.333 |
  | 6 | false gate | 0.167 |
  | 7 | (reached only through adjustments; magnetic is always 7) | 0 |

- `q = (1 + f) / 2`
- `c = s^(1−f) · (log2 s)^f`
- `P_row = c · n` if f = 1, otherwise `P_row = c · (1 − q^n) / (q^n · (1 − q))`

Combining rows, blockers and the score:

- Rows that can be held set independently are **merged**: add their n and treat them as one row.
- Rows gated by separate sidebars or released together are **multiplied**: `P = P_row1 · P_row2 · …`
- A **blocker** (a part that gives no feedback until everything else is set) multiplies P by **4**.
- `W = log2 P` (bits)
- `LDS = round(100 · (W − 3) / 20)`, clamped to 0–100.

**Adjustments**
- Lever rows: +1 rank (a false-gated lever row is rank 7).
- Disc detainers: rank floor 6. A disc-blocking system (LPU "Disc blocker system") adds +1.
- Restricted keyway: +1 rank, only for dimple locks with 3 or more radial rows.
- MIWA U9/PR are **rotary tumblers**, not levers: s = 4 (manufacturer step count), no lever +1. The rank comes only from a source. The U9 uses LPU's false-gate tag, so rank 6. The PR has no shape source, so it is UNSCORED.
- **Detector / lever-freeze = blocker ×4**, only where a patent or teardown documents it for that specific lock. It is never inferred from the brand. Applied so far:
  - Chubb "Definitive" (Detector, 1847 design)
  - NATO Mersey 10-lever (bolt block, Lockwiki)
  - Western Electric 30C (serrated "tumbler lock", Matt Blaze teardown)

**Unranked shapes → UNSCORED.** Shapes outside the rank table are not forced into it. The current list:
- torpedo, shark-fin, Magic DOM, interlocking, tree and tapered drivers, trampoline, mushroom, bottlenose, forked
- graduated spools, rotating gated or finger pins, **sprung sliders**, opposing overset, pyramid, trap elements, butterfly and profile discs, active elements

Sprung sliders are **still unranked**. See the open proposal below.

**Sourcing rules**
- Every input needs a source: the LPU lock page or version text, a manufacturer document, a patent, or a published teardown.
- If any input is unknown, the lock is UNSCORED with the missing input named. Do not estimate.
- **Sourced inputs override reference check values.** A check example that conflicts with a published source is re-based, never kept by fiat.
- LPU variants are scored separately.

Policies used when reading LPU tags:
- LPU tags are taken as authoritative for **blocker presence**. "Disc controller" and "Interactive element" count; no tag means no blocker.
- Mastering not mentioned means 0, flagged "(none stated)".
- A shape needs a **positive** tag.
- Sidepins are scored as sliders (s = 4).
- A product line is every LPU entry sharing any make + model. It is used for the "max 2 per product line" cap.

## Reference checks

The formula reproduces all of these exactly (`python3 src/olrs.py --check`).

| Check | Inputs (v3) | v1 value | **v3 value** |
|---|---|---|---|
| Master Lock #5 | 4 pin standard | 2 | **2** |
| Abloy Classic | 9 disc, false gate | 38 | **38** |
| Kaba Penta | 17 dimple, rank 4 | 39 | **39** |
| Fichet 450 | v1: 8 lever r7 + blocker → v3: **2 × 5 wafers, false gate, released together, no blocker** | 52 | **57** |
| ASSA Twin 6000 | v1: 6 pin r5 × 5 slider false gate → v3: **6 pin r5 × 5 serrated side pins** | 55 | **40** |
| BiLock 12 unmastered | 2 × 6 slider false gate (formula check only; the lock itself is UNSCORED, sprung sliders) | 62 | **62** |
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
