# OLRS Appendix A — Corpus Sampling Study

**Purpose:** test whether the LPU Belt Explorer's own per-lock data can populate
the OLRS Lock Difficulty Score, and whether v2.3's inputs match how LPU actually
tags locks.

**Protocol.** Stratified random sample, 20% of each belt, capped at 45 per belt
(the cap never bound). Sampling frame is the LPU CSV export, 926 rows. Draw is
reproducible: **seed 20260902**. Per-lock mechanism and feature values read from
the static pages at `lpubelts.com/locks/<id>.html`, taken from each page's
`meta-keywords`, which mirrors the visible Locking Mechanisms and Features fields.

**Sample: 164 locks, all nine belts.**

**SUPERSEDED FOR BLACK: `OLRS_black_census.md`** (Appendix C) is a 100% census
of all 96 Black locks. It corrects the Black gating rate from 50% to **29%** —
the 20% draw overstated it by 21 points. Black rows in A.1 and Finding 1 are
superseded; all other belts remain 20% samples and are directional only.

**Corrections: `OLRS_addendum_A1.md`** narrows Finding 1 to Black 1-3 and fixes
four lock-level scoping errors found by reading the records below.

**Raw records: `OLRS_sample_records.md`** (Appendix B), with a machine-readable
copy at `OLRS_sample_records.csv`. Every figure in this appendix recomputes from
those records — verified, not asserted.

---

## A.1 Per-belt results

| Belt | Population | Sampled | Gating tagged | No shape term | Empty record |
|---|---:|---:|---:|---:|---:|
| Black (1–5) | 96 | 20 | ~~50%~~ **29%** | ~~55%~~ 51% | 0 |
| Red | 72 | 14 | 14% | 71% | 0 |
| Brown | 83 | 17 | 0% | 88% | 0 |
| Purple | 115 | 23 | 8% | 65% | 1 |
| Blue | 134 | 27 | 3% | 70% | 2 |
| Green | 149 | 30 | 3% | 86% | 1 |
| Orange | 81 | 16 | 0% | **100%** | 0 |
| Yellow | 67 | 13 | 0% | **100%** | 0 |
| White | 19 | 4 | 0% | **100%** | 1 |
| **Total** | **816** | **164** | **9%**\* | **78%** | **5** |

**Frame: 816 of 926.** The CSV export holds 926 rows; 816 carry a belt. The
other **110 are a single "Unranked" value** — locks present in the Explorer with
no belt assigned. There are no Dan rows and no multi-belt rows in the export;
the 110 were excluded only because there is no belt to stratify on.

That tail is not the easy end. Eight of the 110 carry high-security brand names
(Abloy AVA, Bowley, Clavis, Kaba Gemini T among them), so the Unranked group is
genuinely unassessed rather than trivial. Any claim of corpus coverage should be
stated against 816, not 926.

\* **Gating rate footnote.** "Active element" (2 locks) was counted as gating
alongside "Active sidebar", and it is ambiguous — see finding 8. Counting
sidebar only: Black stays at **50%**, and Blue and Green fall from 3% to **0%**.
Both ambiguous locks were Blue and Green, so the correction *widens* the Black
gap rather than narrowing it. Finding 1 is not inflated.

---

## A.2 Findings

| # | Finding | Evidence | Bears on | Action |
|---|---|---|---|---|
| 1 | **Gating is the signature of Black 1–3, not of Black as a whole.** *(Superseded by Appendix C census.)* Census: **29% of all Black**, 33% of Black 1–3, **0 of 12** Black 4–5. Zero across all three bottom belts. | Census n=96: 33% Black 1–3, 0% Black 4–5; 0–14% every belt below (still samples) | §3.3.F, the second-row-gated rule — v2.3's highest-leverage input | Independent confirmation from LPU's own tagging, scoped correctly. **Black 4–5 is a second population** — long levers and odd sliders reached by count and rank-7 shapes, which is why NATO Mersey sits at 72 with headroom above. See Addendum A-1 §1. |
| 2 | **78% of locks cannot be scored from site data.** No shape term at all, so no §3.3.C rank can be assigned. The bottom three belts are 100% bare. | 128 of 164 | Feasibility of a full 926-lock database | Scoring the corpus is ~700 teardowns, not a scrape. Size the programme accordingly before promising TOOOL a complete database. |
| 3 | **"Unguttable" is a cheap-padlock property, not a high-security one.** 20 instances, every one below Blue, zero in the top five belts. | 20/63 lower-belt locks; 0/101 upper | §5 evidence tiering vs the old §3.8 gutting factor | Confirms v2.2's decision to pull the 0.85 multiplier off the LDS. Keep it in §5. |
| 4 | **"Curtain" is a lever-family trait, not a one-off.** All three instances are Mortise lever locks, spanning Black 5 to Green. | Western Electric 30B, ERA Invincible, Morgan Non British Standard | §3.3.D — nothing in v2.3 represents a curtain | The strongest candidate for a new input. A rotating barrier limiting tool access is close to the keyway demotion but not identical. |
| 5 | **"Trap element" has three instances and no home.** v1.0 scored traps at 5 points; v2.1 dropped the category and v2.3 never restored it. | EVVA DPI, EVVA DPX, Lucznik LC — all Blue | §3.3.C | A trap punishes a wrong probe rather than merely failing to yield. That is a distinct failure mode from a false gate and arguably deserves its own rank. |
| 6 | **Tension-access terms recur.** "Random mid tension" ×2 and "Front/rear tension" ×1. v1.0 had "non-standard tensioning required"; dropped since. | ABUS Plus, Kryptonite, Rosengrens 32A | Nothing in v2.3 | Three instances across 164. Below the §3.7 trigger threshold, but log it. |
| 7 | **Seven shape terms have no rank.** Tapered, torpedo, Magic DOM, trampoline, rotating fingerpins, sprung and unsprung sliders. | 8 instances total | §3.3.C | Each needs a rank assignment before those locks can be worksheeted. All are singletons or pairs, so this is a slow leak, not a blocker. |
| 8 | **"Active element" is ambiguous.** Could be a gated row (§3.3.F) or a blocker (§3.3.G); the two score differently. | BASI K6-RT (Blue), Wilka PR100 Series (Green) | §3.3.F / §3.3.G boundary | Resolve before it becomes load-bearing. I counted it as gating in A.1, which may overstate the gating rate by 2 locks. |
| 9 | **Magnetic mechanisms reach down to Green.** "Magnetic pins" and "Magnet" are not confined to the top belts. | 5 instances, Green through Red | §3.3.A has no magnetic mechanism row | Add a magnetic entry to the positions table, or state that magnetic locks score via rank 7 alone. |
| 10 | **The feature vocabulary does not saturate.** New terms per belt ran 16, 6, 2, 6, 3, 4 — a steady trickle, never trending down. 37 distinct terms in 164 locks. | Full sample | Database schema | Use an extensible feature table, not a fixed enum. *(I called saturation twice during this study and was wrong both times.)* |
| 11 | **Mul-T-Lock is a dimple lock.** The site classes it Dimple; an earlier v2.3 revision "corrected" it to pin-tumbler and called the dimple coding an error. | id `3335df97` | §3.0, §3.4, §3.5 | **Actioned.** Re-scored as dimple `s=5`, merge and blocker retained: **29 → 28**. The false reasoning is retracted in §3.0 rather than quietly amended. This is the only v2.3 change arising from the study. |
| 12 | **"Pin-in-pin" and "Interactive element" are explicit site tags.** Both appear as catalogued components. | Pin-in-pin ×2, Interactive element ×4 | §3.5 Mul-T-Lock resolution | Supports the merge decision and the blocker row being real parts rather than modelling inventions. Does *not* settle the no-feedback claim, which stays a bench question. |

---

## A.3 Feature vocabulary, mapped to v2.3

37 distinct terms. Status counts: 12 already modelled, 9 not difficulty inputs,
7 needing a rank, 5 genuine gaps, 4 unclear.

| Term | n | Maps to | Status |
|---|---:|---|---|
| Unguttable | 20 | §5 evidence tiering | not a difficulty input |
| High pin count | 17 | §3.3.B element count | already in |
| Active sidebar | 14 | §3.3.F gated row | already in |
| Sidepins | 10 | §3.3.F second row | already in |
| False gates | 9 | §3.3.C rank 6 | already in |
| Barrel drivers | 5 | §3.3.C rank 5 | already in |
| Serrated/threaded milling | 5 | §3.3.C rank 2 | already in |
| Partial gut | 4 | §5 evidence tiering | not a difficulty input |
| Interactive element | 4 | §3.3.G blocker row | already in |
| Overmilling | 3 | §3.3.C rank 5 | already in |
| Safe lock | 3 | form factor | not a difficulty input |
| Cabinet lock | 3 | form factor | not a difficulty input |
| **Curtain** | 3 | — | **GAP, lever family** |
| **Trap element** | 3 | — | **GAP, dropped after v1.0** |
| Rotating fingerpins | 2 | §3.3.C rank ? | needs rank |
| Reverse sidebar | 2 | §3.3.F variant? | unclear |
| Gin spool drivers | 2 | §3.3.C rank 5 | already in |
| Undercut milling | 2 | §3.3.C rank 5 | already in |
| Magnetic sliders | 2 | §3.3.C rank 7 | already in |
| Pipe key | 2 | key type | not a difficulty input |
| Double bitted | 2 | key type | not a difficulty input |
| **Random mid tension** | 2 | — | **GAP, dropped after v1.0** |
| Pin-in-pin | 2 | §3.3.F merge into n | already in |
| **Active element** | 2 | §3.3.F or §3.3.G | **ambiguous** |
| **Magnetic pins** | 2 | rank 7; §3.3.A has no magnetic row | **GAP** |
| Mortise | 2 | form factor | not a difficulty input |
| Rotors | 1 | §3.3.G blocker row | likely fits |
| Shutter | 1 | §3.3.G blocker row | likely fits |
| Flat steel key | 1 | key type | not a difficulty input |
| **Front/rear tension** | 1 | — | **GAP, dropped after v1.0** |
| Torpedo keypins | 1 | §3.3.C rank ? | needs rank |
| Magic DOM drivers | 1 | §3.3.C rank ? | needs rank |
| Sprung sliders | 1 | §3.3.C rank ? | needs rank |
| Tapered drivers | 1 | §3.3.C rank ? | needs rank |
| Unsprung sliders | 1 | §3.3.C rank ? | needs rank |
| Trampoline drivers | 1 | §3.3.C rank ? | needs rank |
| Pin key | 1 | key type | not a difficulty input |

### Mechanism values observed

Pin-tumbler, Dimple, Lever, Lever/sidebar, Slider, Disc detainer, Wafer,
Pump/push, Magnet, Sidebar.

Two notes for §3.3.A. **"Lever/sidebar" is a single site value**, which cuts
across v2.3's separate lever and sidebar handling — and it is the most common
mechanism in the Black sample at 7 of 20. **"Pump/push"** appears 6 times and has
no entry in the positions table.

---

## A.3b What changed in v2.3, and what did not

**Changed — one item only.** Finding 11, Mul-T-Lock re-scored to dimple, 29 → 28.

**Added as table entries, not as new operators:**

| Addition | Form | Why not an operator |
|---|---|---|
| Magnetic | Score via rank 7 alone; polarity is not a depth | Rank 7 already exists. Magnetic pins reaching Green just means rank 7 is not a Black-belt-only class. |
| Pump / push | Provisional `s = 4`, cite later | Six instances. Needs a number, not a theory. |
| Lever/sidebar | Mechanism class note: lever demotion on the lever row, gate the sidebar row, only where both parts physically exist | 7 of 20 Black locks. This is what Black actually looks like. Double-counting is the risk, so the note says when not to. |
| Feature schema | Extensible list, not a fixed enum | Finding 10: 37 terms in 164 locks, no saturation. |

**Pre-drafted but NOT adopted:** the curtain rule (§3.6b). Three instances, all
mortise levers. Draft language is held in reserve with stated adoption
conditions — worksheet all three first, and confirm the rule does not also fire
on ordinary lever covers.

**Explicitly not changed:** trap element stays at rank 6; tension-access terms
stay a log line; the seven unranked shape terms stay unranked. Three instances
is not a rank, and adopting on that evidence would repeat the v2.2 error of
shipping a rule with one customer.

---

## A.4 What this study does not show

Two limits matter enough that the 78% figure should never be quoted without
them, in either direction:

**1. Silence and absence are stacked.** A missing "False gates" tag may mean the
lock has none, or that nobody wrote it down. **78% is an upper bound on the
teardown burden, not a measurement of it.** Anyone using it to argue the corpus
is unscoreable is overreading; anyone using its softness to argue the burden is
small is also overreading.

**2. The site cannot see the load-bearing line.** Nothing in the data
distinguishes a 2-row from a 3-row dimple — and that is exactly the boundary
§3.3.D criterion 1 turns on. Kaba 8 needs a photo, not a keyword. The one field
that would settle the most contested rule in Section 3 is the one field that
isn't there.

Also outside this study:

- Element counts. "High pin count" is a flag, not a number, so `n` still comes
  from the version string or a teardown.
- Anything about tolerances, bitting or wear.

---

## A.4b Programme sizing

The 16-sheet pack is a **core, not a prototype of a 926-lock file.**

| Band | Locks | Approach | Commitment |
|---|---:|---|---|
| Black | 96 | Teardown | Score in full. Gating and shape terms occur often enough here to matter, and this is the band where the model's structure is load-bearing. |
| Red | 72 | Teardown | Score in full, same reason. |
| Brown → Blue | 332 | Mixed | Opportunistic. Site data gives mechanism and gating; shape needs a gut. |
| Green and below | 316 | Deferred | **Do not commit to LDS-complete.** These are "n pins, standard, LDS 2–14" until someone guts them. Orange, Yellow and White are 100% bare of shape terms. |
| Unranked | 110 | Out of scope for now | No belt to compare against; 8 carry high-security brands and need individual assessment. |

**What to say out loud, in this order:** Finding 1 says the model is pointed at
the right high-end structure. Finding 2 says the database pitch has to shrink.
Both are wins, and stating the second one first is what makes the first one
credible.

---

## A.5 Reproducing the draw

```python
import csv, random
rows = list(csv.DictReader(open('lpubeltsData.csv', encoding='utf-8')))
random.seed(20260902)
for belt in ["Black 1","Black 2","Black 3","Black 4","Black 5",
             "Red","Brown","Purple","Blue","Green","Orange","Yellow","White"]:
    pool = [r for r in rows if r['belt'] == belt]
    k = min(45, max(1, round(len(pool) * 0.20)))
    sample = random.sample(pool, k)
```

Belts drawn in the order listed. Detail pages fetched at
`https://lpubelts.com/locks/<id>.html`.

Corpus licensing: the LPU Belt Explorer is released under The Unlicense.
