# OLRS Appendix C — Black Belt Census (100%)

All **96 Black-belt locks**, not a sample. Run to test whether the 20% draw's
headline figure survived. **It did not survive intact.**

Raw records: `OLRS_black_census.csv`.

---

## C.1 The correction

| Measure | 20% sample (n=20) | **Census (n=96)** |
|---|---:|---:|
| Active sidebar | **50%** | **29%** |
| No shape term | 55% | 51% |

**The gating rate was overstated by 21 points.** The 95% confidence interval on
a 10-of-20 estimate runs 28% to 72%, so the census value sits at the very bottom
edge of it. This is expected noise at n=20, not a data error — but the point
estimate was quoted bare in Appendix A Finding 1 and in the recommended board
language, and it should not have been.

**Corrected Finding 1:** Active sidebar is tagged on **29% of Black-belt locks**,
against 0–14% on every belt below.

---

## C.2 What the census confirms, and strengthens

The structural claim from Addendum A-1 §1 is now on full population:

| Slice | n | Gated | No shape term |
|---|---:|---:|---:|
| Black 1 | 46 | 28% | 47% |
| Black 2 | 29 | **44%** | 41% |
| Black 3 | 9 | 22% | 55% |
| Black 4 | 4 | **0%** | 75% |
| Black 5 | 8 | **0%** | 87% |
| **Black 1–3** | **84** | **33%** | 46% |
| **Black 4–5** | **12** | **0%** | 83% |
| **All Black** | **96** | **29%** | **51%** |

**Black 4–5 is 0 of 12 on the full population**, not 0 of 3 on a sample. That
finding is no longer an artifact of a small draw — it is a census fact, and it is
the more valuable half of Finding 1.

Two populations wearing one belt colour:

- **Black 1–3** — gated second rows. BiLock, EVVA, ASSA Twin, Fichet 450, IKON
  WSW. v2.3's gating operator is aimed at exactly this class.
- **Black 4–5** — long lever packs, safe locks, odd sliders. Reached by element
  count and rank-7 shapes. Zero sidebars in twelve locks. This is why NATO Mersey
  computes to 72 with headroom above it rather than pushing the ceiling.

The no-shape rate held: 55% sampled, 51% census.

---

## C.3 Is Black still distinctive at 29%?

| Belt | Gating | Basis |
|---|---:|---|
| **Black** | **29%** | census, n=96 |
| Red | 14% | 20% sample, n=14 |
| Purple | 8% | 20% sample, n=23 |
| Blue | 3% | 20% sample, n=27 |
| Green | 3% | 20% sample, n=30 |
| Brown | 0% | 20% sample, n=17 |

Still roughly twice Red and four times everything else. **The finding holds; its
magnitude halves.**

**Caveat that must travel with this table.** Every comparison row is still a 20%
sample carrying the same noise that just cost the Black figure 21 points. Red's
14% is 2 of 14, with a confidence interval running roughly 0–33%. The gap between
Black and the rest is real and directional; its size is not pinned down. A census
of Red (72 locks) is the cheapest way to fix that, and it is the band that
matters second-most for scoring.

---

## C.4 Vocabulary the census found

Eleven terms invisible in the 20% draw. The sample missed them because they
cluster on disc detainers, which are thin at Black.

| Term | n | Note |
|---|---:|---|
| Bi-directional | 4 | |
| **Disc steering system** | 3 | |
| **Disc blocker system** | 3 | **LPU's own name for the §3.3.D DBS demotion** |
| **Disc controller** | 3 | **LPU's own name for the §3.3.G blocker row** |
| Front tension | 3 | tension-access family, now 8 instances corpus-wide |
| Rear tension | 2 | |
| Tree drivers | 1 | needs a rank |
| Interlocking pins | 1 | needs a rank |
| Shark fin keypins | 1 | needs a rank |
| Profile discs | 1 | |
| Magnetic rotors | 1 | |

**Two of these validate v2.3 directly.** "Disc blocker system" and "Disc
controller" are LPU's own vocabulary for the two mechanisms I modelled as the DBS
demotion and the blocker row. Those were derived from mechanism reasoning without
knowing LPU had named them. Independent convergence on both the part and its
role is stronger evidence than either the formula argument or the sample was.

**And the tension family is now at eight instances corpus-wide** — Front tension
×3, Rear tension ×2, Front/rear tension ×2, Random mid tension ×2. That crosses
the threshold where "log it" stops being adequate. Non-standard tensioning was in
v1.0, was dropped, and the data keeps asking for it back.

---

## C.5 Method note

The 20% protocol was adequate for direction and inadequate for magnitude. Every
percentage in Appendix A should be read as directional only, with the exception
of the Black rows superseded here.

**What went wrong is worth stating plainly.** The 50% figure was the single
number recommended for the board pitch, and it was 21 points high. It was quoted
from a 20-lock draw without a confidence interval, and stratified sampling at
20% of small belts produces slices of 4, 9 and 14 locks where that is not
defensible. The census cost eight browser calls.

**Recommendation:** census Red (72) before quoting any comparison figure. Below
Red the 20% sample is sufficient for the one claim that band actually supports —
that shape terms are largely absent — which is a coverage statement, not a rate.
