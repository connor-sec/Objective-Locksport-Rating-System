# OLRS Addendum A-1 — Corrections from the raw records

**Not v2.4.** No rule in §3 changes. This narrows four claims that the aggregate
tables in Appendix A stated too coarsely, and names four locks whose worksheets
need a qualifier. Every item below was found by reading `OLRS_sample_records.csv`,
which is the point of having published it.

---

## 1. Finding 1 is scoped to Black 1–3

**As published:** "Active sidebar is tagged on half of Black-belt locks."

**Corrected:** gated second rows dominate **Black 1–3**. Black 4–5 is a different
population.

| Slice | Sidebar | Locks in draw |
|---|---|---|
| Black 1–3 | **10 / 17** | — |
| Black 4–5 | **0 / 3** | Chubb 6K174 Isolator (Safe lock); Western Electric 30B (Curtain, False gates); Yuema 750 (Reverse sidebar) |

This strengthens the finding rather than weakening it. The common high-security
class — Bilock, EVVA, ASSA Twin, Fichet 450, IKON WSW — is gated, and v2.3's
gating operator is aimed correctly at it. **Black 5 is long levers and odd
sliders, reached by element count and rank-7 shapes rather than by gating**,
which is exactly why NATO Mersey lands at 72 with headroom above it.

Two structures, one belt colour. Say so.

---

## 2. Kaba 8 cannot be read from the site — by id

**Appendix A.4 point 2 said "nothing distinguishes 2-row from 3-row dimple."
The specific case is worse than the generic sentence.**

> Blue, id `5c2f5101`, version string: **"2 row and 3 row, <9 pins"**

LPU puts both sides of the boundary in **one row of the export**. The lock I used
as the §3.3.D criterion-1 boundary test — 2-row excluded at 14, 3-row included at
24 — cannot be assigned to either side from site data at all.

**The 2-row / 3-row split is a teardown rule, not a data rule.** Both worksheets
in the pack are hypothetical until someone photographs a Kaba 8 core.

---

## 3. Mul-T-Lock is three locks, not one sheet

| LPU row | Belt | Version | Tags | LDS |
|---|---|---|---|---|
| Jr, Classic, Interactive | Purple | 5 pin stacks, ≥4 spooled drivers | Pin-in-pin, **Interactive element** | **28** |
| Classic, Interactive | Blue | 4 pins, 4 spooled drivers | Pin-in-pin only | **14** |
| 7X7 | Green | — | none | **unscored** |

**The 28 is legal only on SKUs that carry the interactive part.** The Blue row
has no interactive tag, so it is the merged dimple row alone — and it has four
stacks, not five, so `n = 8`.

*Note: this gives 14, not the 18 estimated in review. 18 corresponds to `n = 10`
without a blocker; the Blue variant's four stacks make it `n = 8`.*

The worksheet must name the SKU. One family name invites a "you flattened LPU's
split" complaint that costs nothing to avoid.

**And the blocker row is a part type, not a Mul-T-Lock feature.** "Interactive
element" also appears on:

- Bricard Chifral / ABUS EP10 / CISA RS3 (Brown)
- DOM ix 6 sr (Purple)
- TESA TK100 (Purple)

If the bench test in §3.5 confirms no feedback until the plug is ready to turn,
**all four take the same `P × 4`.** If it fails, none do. There is no version of
this where Mul-T-Lock gets a blocker and the other three do not.

---

## 4. ASSA 700 — the worksheet is the Red variant

LPU has already split this model, and the sample drew the other one:

| Variant | Belt | Shape | LDS |
|---|---|---|---|
| 7 pin, barrel + countermilled | Red | rank 5 | **24** ← the worksheet |
| 7 pin, spools, no countermilling | Blue | rank 3 | **14** ← in the sample |

**Retitle the sheet "ASSA 700 (barrel + countermilled variant)."** Left
unqualified, a 24 sitting against a Blue-belt lock reads as an inversion I
invented, when in fact the model and LPU agree — they are two different locks and
the model separates them by ten points.

---

## 5. Smaller flags

| Item | What the records show | Action |
|---|---|---|
| **UrbanAlps SK1 / SK2** | Black 1 and Black 2, tagged **only** "Partial gut" | Proof that belt ≠ shape tags. High belt, almost no LDS inputs. Cite in A.4 as the cleanest example of the silence-vs-absence problem. |
| **Fichet 450 × 2** | Black 1 (1 mastered lever), Black 2 (0 mastered levers) | Working as intended — this is `n` subtraction visible in LPU's own split. Keep both when Black is scored. |
| **Fichet 787** | Version says **"no blocker"**; features say **Shutter** | Do **not** add a blocker row against their explicit version string. Shutter stays unmodelled pending a photo. |
| **Yuema 750** | Black 5, **"Reverse sidebar" only** — a term still marked *unclear* in A.3 | §3.11 reserves top-band headroom partly for this lock. **Headroom cannot be reserved for a lock that has not been coded.** Either code it or drop it from the headroom argument. |
| **Finding 8 second lock** | **Wilka PR100 Series, TH6, SI6** (Green), not "Winkhaus-class" | Correct the name in A.2. |
| **Pump/push count** | **6** records, not 5 | Correct in §3.3.A note and A.2 finding 9. |

---

## 6. Holding the line

Unchanged, deliberately:

- **No ranks** for torpedo keypins, Magic DOM drivers, or trampoline drivers.
  Still singletons. Appearing in a sample is not evidence of a rank.
- **"Rotors" on Mottura C43** gets no free blocker row. It is Black 1, dimple, no
  other tags — and it must pass the same rest-state test as the interactive
  element before it earns `P × 4`. One tag is not a mechanism argument.
- **Curtain** stays pre-drafted in §3.6b, not adopted.
- **Trap element** stays at rank 6.

---

## 7. What this addendum demonstrates

Four of the six items above were invisible in the aggregate tables and obvious in
the raw rows. Appendix B existed for one turn before it caught a scoping error in
the project's headline finding, a mis-titled worksheet, and a family flattened
into a single sheet.

That is the argument for the worksheet-and-records format over a scored database:
**a published record can be read against the claim it supports.** A number in a
summary table cannot.
