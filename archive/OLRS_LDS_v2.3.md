# OLRS Section 3 — Lock Difficulty Score (LDS) v2.3

Supersedes v2.2. The formula, the blocker row, the holdable/gated test and the
worksheet are unchanged. v2.3 exists because v2.2 shipped the keyway demotion
without a trigger, applied it to two locks, and never wrote down why the other
six candidates were spared. That made it a Penta patch wearing a general rule.

v2.3 publishes the trigger, walks every candidate through it in public, and
reverses one of v2.2's two applications.

---

## 3.0 What changed

**The keyway trigger is now a closed test with exclusions** (3.3.D). v2.2's
wording — "reaching one element requires withdrawing from, or passing over,
another" — is true of almost every interesting lock. Read literally it hands a
free band to every high-security pin lock.

**Mul-T-Lock Interactive loses the keyway demotion.** It fails the tighter test:
single row, one wall, picks with a standard hook. The interactive element itself
is priced as a blocker row instead: **24 → 28.**

*Correction, post-Appendix A.* An earlier revision of this section also re-coded
the lock from dimple `s = 5` to pin tumbler `s = 6` and described the dimple
coding as an error. **That was wrong.** The LPU Explorer classes Mul-T-Lock as
Dimple (id `3335df97`), and it also tags "Pin-in-pin" and "Interactive element"
explicitly. The mechanism stays dimple; only the keyway demotion was misapplied.
The score moves by one point, but the reasoning published for it was false and
is retracted here rather than quietly amended.

**The demotion's effect scales with `n`, and that is now disclosed** rather than
left for a reviewer to find (3.3.E).

**A second family step for radial dimple is documented but not applied**, with
the condition that would justify it (3.7).

*Post-census note (Appendix D, all 964 locks).* **No rule in this section changed
as a result of the census.** The algebra, the demotions, the row rule and the
blocker row are untouched. What changed is one **rejection** — the curtain draft,
which the census disproved (3.6b) — and two **promotions from "log line" to
"decision required"**, trap and tension access (3.6c). The census also sized the
shape-rank backlog at 22 terms rather than 7 (3.6d).

That is the correct outcome. A census of LPU's *tags* can tell us which questions
must be answered and which drafted rules are wrong. It cannot tell us what a
rank should be, because frequency is not a mechanism argument. Two of the
census's most useful results were **falsifying a rule I had drafted** and
**confirming that "Disc blocker system" and "Disc controller" are LPU's own names
for mechanisms already in 3.3.D and 3.3.G** — arrived at independently.

---

## 3.1 Premise (unchanged)

Difficulty is the probe-work needed to resolve internal state: how many discrete
states exist, how much information one probe returns, and whether finished work
survives the next probe. The third is why security elements are not "plus 3
points" — a false set can throw away the stack, which is exponential in element
count.

---

## 3.2 The formula (unchanged)

```
For each row:
    q = (1 + f) / 2                         progress durability
    c = s^(1-f) × (log2 s)^f                cost to resolve one element
    P_row = c × n                           if f = 1
    P_row = c × (1 − q^n) / (q^n × (1−q))   otherwise

Gated rows multiply:     P = P_row1 × P_row2 × …
Holdable rows merge:     one row with n = n1 + n2 + …

W   = log2(P)
LDS = clamp(0, 100, round(100 × (W − 3) / 20))
```

Five LDS = one bit = double the work. No gutting multiplier; verifiability is an
evidence rule, not a difficulty rule.

---

## 3.3 Inputs

### A. Positions per element `s`

| Mechanism | `s` | Note |
|---|---:|---|
| Pin tumbler | 6 | |
| Dimple | 5 | |
| Lever | 5 | |
| Disc detainer | 6 | |
| Slider | 4 | See the 3KS warning in 3.8 |
| Wafer | 5 | |
| Pump / push | 4 | Provisional. Six instances in the Appendix A sample and no cited depths yet |
| Magnetic | — | Score via rank 7 alone; polarity is not a depth. Rank 7 is not a Black-belt-only class — magnetic pins appear down to Green |

Override only from cited manufacturer depths.

**Mechanism class note — "Lever/sidebar."** The LPU Explorer uses this as a
single value, and it is the most common mechanism at Black belt (7 of 20 in the
Appendix A sample). It is not one mechanism for scoring purposes. Where both
parts are physically present: apply the **lever demotion to the lever row** and
**gate the sidebar row** against it. Where only one is present, score only that
one. Do not charge both unless both exist in the lock.

### B. Element count `n`

Plain integer per row. Mastered elements subtracted before scoring.

### C. Shape `f` — worst-wins

| Rank | Shape | `f` |
|---:|---|---:|
| 1 | all standard | 1.000 |
| 2 | serrated | 0.833 |
| 3 | spool | 0.667 |
| 4 | T-pin / T-spool | 0.500 |
| 5 | barrel / gin + countermilling | 0.333 |
| 6 | false gate | 0.167 |
| 7 | nothing to sense | 0.000 |

Even sevenths. Rank position is the only input.

### D. The four demotions — and the keyway trigger

All four are the same operation: move the row one rank down the table above.

| Demotion | Rule |
|---|---|
| **Lever** | −1 rank. Nothing springs a lever home. |
| **Disc detainer** | Floor at rank 6. Every production disc carries a false gate. |
| **Disc blocking** | −1 further. Protec/Protec2 DBS: discs couple under load. |
| **Restricted keyway** | −1 rank, **only** under the closed test below. |

#### Keyway demotion — inclusion test

Apply the demotion when **at least one** of these is true and recorded:

1. Elements sit on **more than one wall** of the keyway — radial or multi-row
   dimple, three rows or more.
2. A **mechanism-specific tool is required to contact the elements at all** —
   not merely that a better hook helps.
3. You **cannot address the binding element without fully exiting another
   element's cut**.

#### Keyway demotion — exclusion list

Do **not** apply it for:

- A deep or paracentric pin keyway that you still pick with a standard hook.
  Depth and warding are not access denial.
- **Disc detainers.** Already floored at rank 6, and DBS-demoted where present.
- **Sidebars already modelled as a gated second row** — ASSA Twin, EVVA 3KS,
  BiLock. That gated row *is* the access cost. Charging it twice is
  double-counting the same physical fact.

The exclusion that matters most is the third. Without it, every sidebar lock in
the corpus takes a second hit for a cost already priced into its gating.

### E. Disclosure: the demotion scales with `n`

One rank is not a small dial, because the reset model compounds it:

| `n` | Before | After | Jump |
|---:|---:|---:|---:|
| 6 | 11 | 15 | +4 |
| 10 | 18 | 24 | +6 |
| 14 | 24 | 33 | +9 |
| 17 | 28 | 39 | +11 |
| 21 | 33 | 47 | +14 |

This is correct behaviour — a bad mouth costs more when there are more elements
to reach — but it means **the payoff for gaming the trigger grows with pin
count.** That is the reason the test above is closed rather than descriptive, and
the reason the decision goes on the worksheet with its criterion number.

### F. Rows — the composition rule (unchanged)

> Merge rows you can hold. Multiply rows you cannot.

Merging handles what is mechanically one search. The keyway demotion handles what
is physically hard to reach. v2.0 conflated the two and used multiplication for
both, which is why it overshot.

### G. Blocker row (unchanged)

`n = 1, s = 2, f = 0` → **P = 4**, derived rather than asserted.

---

## 3.4 The public walk

Every candidate in the example table, run through the test in 3.3.D. The
"demoted" column shows what the lock *would* have scored, so the cost of each
exclusion is visible.

A keyway demotion attaches to **the row whose elements the keyway blocks**, not
to every row in the lock. The "if demoted" column below applies it to that row
only.

| Lock | Kept | If demoted | Decision |
|---|---:|---:|---|
| ASSA 700 | **24** | 30 | EXCLUDE — restricted section, single row, standard hook |
| ASSA Twin 6000 | **55** | 61 | EXCLUDE — side-pin row is already the access cost |
| Abloy Classic 9 | **38** | 48 | EXCLUDE — disc family, already floored at rank 6 |
| Abloy Protec2 | **68** | 68 *(no-op)* | EXCLUDE — pack already at rank 7 via DBS; a further demotion returns rank 7 by construction, so the test cannot move this lock |
| EVVA 3KS | **62** | 75 | EXCLUDE — both banks already gated rows |
| Kwikset / Schlage 5-pin | **3** | 6 | EXCLUDE — cheap paracentric, standard hook |
| Mul-T-Lock Interactive | **28** | 34 | EXCLUDE — single wall, standard hook. Score includes an interactive-element blocker row, see 3.5 |
| **Kaba Penta** | **39** | 39 | **INCLUDE** — criterion 1 only, see below |

Exactly one lock in the eighteen-lock example table qualifies.

#### Criterion 2 ruling: a class tool does not satisfy it

This was ambiguous in v2.2 and had to be settled before someone settled it the
other way. **A tool that is generic to a mechanism class — a dimple pick, a
tension wrench, a hook — does not satisfy criterion 2.** Criterion 2 requires a
tool specific to that lock or family with no generic equivalent.

Consequence: **Penta qualifies on criterion 1 alone** (elements on more than one
wall, three rows or more). Criterion 2's remaining scope is narrow, because the
tools that would trigger it — disc picks, bi-picks, foils — belong to families
already excluded.

Second consequence, and it is a real line: **two-row dimple locks do not
qualify.** ABUS Bravus and any two-row Kaba take no demotion. Criterion 1 says
three rows or more, and that boundary is now load-bearing rather than decorative.

### Does the rule generalise, or only rescue Penta?

The example table cannot answer that, because it holds one radial dimple lock.
The corpus holds **58**. And the Kaba line is a natural experiment: LPU rates
each variant separately, and between variants only pin count and row count change.

| Variant | `n` | LPU | No demotion | Demoted |
|---|---:|---|---:|---:|
| Kaba Micro | 6 | Green | 11 | 15 |
| Kaba 8, <9 pin | 8 | Blue | 14 | 20 |
| Kaba 8, 3-row ≥9 | 10 | Purple | 18 | 24 |
| Kaba 14, <13 | 12 | Brown | 21 | 29 |
| Kaba 14, 13+ | 14 | Red | 24 | 33 |
| Penta / quattro, <15 | 14 | Red | 24 | 33 |
| Penta / quattro, 15–20 | 17 | Black 1 | 28 | 39 |
| Penta / quattro, 21+ | 21 | Black 2 | 33 | 47 |
| Kaba Star, ≥5 rows, 21+ | 22 | Black 2 | 35 | 49 |

**The family spans four belt levels, Green to Black 2.** Undemoted it compresses
into 24 LDS points; demoted it occupies 34. A family crossing four belt levels
should not fit in twenty-four points.

That is an argument for the rule that never mentions Penta — which is the test
the critique correctly demanded.

---

## 3.5 Rescored examples

| Lock | Coding | Bits | **v2.3** | v2.2 | v2.1 |
|---|---|---:|---:|---:|---:|
| Master Lock #5 | 4 pin, standard | 3.4 | **2** | 2 | 2 |
| ABUS 55/30 | 4 pin, standard | 3.4 | **2** | 2 | 2 |
| American 1100 | 6 pin, serrated | 4.6 | **8** | 8 | 8 |
| PACLOCK 90A | 6 pin, spool | 5.3 | **12** | 12 | 12 |
| ABUS C83 | 5 pin, T-pin | 5.7 | **13** | 13 | 13 |
| PACLOCK 90A-PRO | 7 pin, spool | 5.7 | **14** | 14 | 14 |
| Mul-T-Lock Interactive | dimple s=5, n=10 merged + interactive blocker row | 8.6 | **28** | 24 | 18 |
| ASSA 700 | 7 pin, barrel + countermill | 7.8 | **24** | 24 | 24 |
| Chubb 110 | 5 lever, demoted to rank 7 | 8.3 | **26** | 26 | 26 |
| Abloy Classic 9 | 9 disc, false gate | 10.6 | **38** | 38 | 38 |
| Kaba Penta | n=17 merged, keyway demotion (criterion 1) | 10.8 | **39** | 39 | 28 |
| BiLock 12/4 mastered | two gated banks, n=4+4 | 12.1 | **45** | 45 | 45 |
| Fichet 450 8-lever | 8 lever rank 7 + fence blocker | 13.3 | **52** | 52 | 52 |
| ASSA Twin 6000 | 6 pin barrel gated with 5 side | 14.0 | **55** | 55 | 55 |
| EVVA 3KS | two gated banks of 6 sliders | 15.4 | **62** | 62 | 62 |
| BiLock 12 unmastered | two gated banks of 6 | 15.4 | **62** | 62 | 62 |
| Abloy Protec2 | 11 disc DBS + controller | 16.6 | **68** | 68 | 68 |
| NATO Mersey 14-lever | 14 lever, rank 7 | 17.3 | **72** | 72 | 72 |

**Distribution**

| Band | v2.1 | v2.2 | **v2.3** |
|---|---:|---:|---:|
| 0–20 | 7 | 6 | **6** |
| 21–40 | 4 | 5 | **5** |
| 41–60 | 3 | 3 | **3** |
| 61–80 | 4 | 4 | **4** |
| 81–100 | 0 | 0 | **0** |

One ordering inversion against LPU remains: EVVA 3KS at 62 above the level-6
cluster. See 3.8.

**Mul-T-Lock Interactive: open coding closed at 28.** The merge/gate test is not
"can the element be isolated" but "does finished work survive the next probe."
All ten elements sit in one plug and one tension domain, outer and inner pins
break at different heights so both are separately felt, and once set both stay
set. Merge is correct; the gated-inner-row reading (34) is rejected.

Working that argument surfaced a part neither reading priced: the **interactive
element** is a spring-loaded pin that must be actuated before the plug will
turn — a rest-state gate with no partial credit, which is a blocker row under
3.3.G. Distinct physical part, and the pin row is scored at spool, so it is not
double-counted. Resolves to **28** — a midpoint of the old 19–34 range, but
arrived at by adding a physical part rather than by splitting the difference.
The distinction matters: 28 is defensible only because a specific component was
identified and priced, not because it sits between two other answers.

**The blocker row on this lock is a falsifiable claim.** It is legal under
3.3.G only if the interactive element is a rest-state clutch giving no partial
credit — the same species as a Protec2 controller or a Fichet fence. If a picker
can feel and set it the way a pin is set, it belongs in the `n = 10` row and the
score returns to **19**. The test is: *no feedback until the plug is ready to
turn.* Chapter video showing feedback removes the blocker row.

---

## 3.6 Penta at 39, next to Abloy Classic at 38

A reviewer will ask why a 17-pin Kaba sits beside a 9-disc Abloy. The answer is
that the band is a work estimate, not a job description:

> Classic is a short coupled disc pack. Penta is a long holdable pin stack with a
> bad mouth. Same band does not mean same job.

Both resolve to about 10.7 bits of probe work by different routes — few elements
that couple tightly, versus many elements that stay set but are hard to reach.

**39 is a choice, not a settlement.** It leaves Penta roughly two LPU levels
below the level-6 cluster at 52–62. If that sentence above reads as wrong to
people who pick both, the model is under-pricing radial access and the fix is
3.7 — not another Penta-only adjustment.

---

## 3.6b Curtain — REJECTED

*Was "pre-drafted, held in reserve" on three instances. The full-corpus census
(Appendix D) found 31, and the composition kills the rule.*

**Draft language, now withdrawn:**

> ~~If the curtain must be parked before the binding lever is addressable, apply
> the keyway demotion to the lever row.~~

**Why it fails.** The 31 curtain locks are not a high-security family. The low
end is dominated by cheap British mortise sashlocks — Squire 440, Squire 660,
Squire Defiant, ERA Pro-Fit, Eclipse, Eurospec, Yale 5-lever — sitting at Yellow
and Orange **because they are easy**. The list also includes a disc detainer
(Robur, Black 2), so it is not even confined to levers.

**Twelve of the 31 are Yellow, Orange or Green.** The rule as drafted would have
demoted a Squire Defiant. A curtain on a British sashlock is a dust cover, not
an access cost.

The adoption condition I wrote — "confirm it does not also fire on ordinary lever
covers" — was treated as a formality. It was the entire question, and the answer
is that it fires on twelve locks it must not touch.

**Curtain is not modelled.** If it is ever revisited, the unit of analysis is
*this specific curtain on this specific lock*, established by teardown — never
the tag.

## 3.6c Trap and tension — decisions now required

Both were dismissed as "log lines" at three instances each in the 20% sample.
The census puts them at **17** and **20**. Neither is a log line.

| Family | Census | Terms | v1.0 had it? |
|---|---:|---|---|
| Trap | 17 | Trap element, Trap Element, Trap Pins | yes, 5 pts — dropped after v1.0 |
| Tension access | 20 | Rear / Front / Front-rear / Random mid tension | yes, "non-standard tensioning" — dropped |

**Frequency is not a mechanism argument.** What the counts buy is the right to
demand an answer. One is answered here; one is not.

### Tension access — RESOLVED, stays out of the LDS

Non-standard tensioning determines **which wrench you need**, not how much probe
work the lock costs. That is a tool constraint, and tool constraints were removed
from the LDS in v2.0 when the gear class was pulled out — needing a bi-pick is a
purchase, not a skill, and needing a rear-tension wrench is the same claim.

All 20 instances — Rear, Front, Front/rear, Random mid — are **out of scope for
difficulty**. Record them on the worksheet as a gear note if useful. They do not
enter `P`.

*"Random mid tension" is the one that could be argued back in, since a tension
point that must be found rather than known does change probe cost. If someone
makes that case, it is a case about that specific mechanism on three specific
locks, not about the tension family.*

### Trap — still open, one test

Does a trap **discard other already-set elements**, or only fail the probe that
hit it?

- Only fails its own probe → it is a false gate. **Stays at rank 6.**
- Dumps the stack → a distinct failure mode below rank 6, and the ladder needs an
  eighth position.

**This is the only census item that can still change the math.** It requires a
teardown or a bench demonstration, not more counting. Until that exists, trap
sits at rank 6.

## 3.6d The shape-rank backlog

The census leaves **22 shape terms with no rank, covering 111 instances** — a
much larger gap than the 7 terms the sample suggested. Largest: Sprung sliders
(23), Torpedo keypins (14), Tapered drivers (12), Rotating fingerpins (10),
Unsprung sliders (9).

**Do not assign 22 ranks from frequency.** The ranking rule is unchanged and is
the only defensible route:

> A new shape takes the rank of the existing shape whose **failure mode** it
> matches. If it matches none, it does not get a rank until someone can say what
> it does that the seven existing ranks do not.

That is a per-term mechanism argument, not a table-filling exercise. Until it is
done, those 111 instances are locks that cannot be worksheeted — which is a
scoping fact for the programme, not a defect in the formula.

**And most of them will not need a new rank.** Sprung and unsprung sliders are
almost certainly the *same rank with different `s`*, or a slider row already
carrying rank 6 — a worksheet argument about one family, settled once, not a
Section 3 change. Expect the 22 terms to collapse into a handful of family
arguments rather than 22 decisions.

*Data hygiene: the corpus contains case-duplicate tags — "Trap element" / "Trap
Element", "Sprung sliders" / "Sprung Sliders". Normalise before counting.*

## 3.6e Two things the census must not be used for

**Do not refit the formula to the gating curve.** Belt is not LDS. "27% of Black
locks carry a sidebar tag" is a fact about LPU's tagging and about what
manufacturers build; it is not a measurement of restart-work. `q = (1+f)/2`, the
seven ranks and the two composition operators are unaffected by any tag
frequency, and fitting them to a belt distribution would re-import the
subjectivity the whole project exists to remove.

**Do not treat the census as calibration data.** Two reasons, both fatal:

1. **64 locks carry LPU's own "Under Review ⚑" flag** — ratings the maintainers
   themselves consider contested.
2. **The tags mix silence with absence.** A lock without "False gates" may have
   none, or may simply never have been documented. 76% of the corpus carries no
   shape term at all.

Calibration needs recorded open attempts against known pinning, per §7. It does
not come from a tag census, however complete.

**What the census did establish about the model** is that the second path is
already present and does not need a new term. Black 4–5 — thirteen locks, zero
gated — is reached by large `n` at rank 7, which is exactly how NATO Mersey
computes to 72. Two structures, one belt colour, both already in the algebra.

## 3.7 Second family step for radial dimple — documented, not applied

If radial dimple needs more, it takes a **second family step applied to the
whole class**, never a per-lock knob:

| | One step (current) | Two steps |
|---|---:|---:|
| Kaba Penta (n=17) | 39 | 52 |
| Kaba quattro (n=21) | 47 | 64 |

**Trigger condition for adopting it:** at least twenty verified opens across
three or more distinct radial-dimple models showing systematic under-scoring,
per the Section 7 recalibration threshold. Not one contested lock, and not
because it lands closer to LPU.

---

## 3.8 Still open

- **EVVA 3KS remains the outlier** at 62, above Fichet 450 and ASSA Twin, which
  LPU puts a level higher. The `s = 8` override from v2.1 would lift it to 71 and
  push it further above BiLock unmastered at 62, when LPU has 3KS a level
  *below* BiLock. **Do not apply that override** until the pair is resolved. The
  citation being real does not make the result right.
- **`q = (1+f)/2`** is still a modelling choice. One function, not twelve
  feature weights.
- **Partly-holdable rows have no operator.** The binary will be wrong for some
  hybrids. Log disputes; add a third operator only when two or more families
  need it.
- **The keyway demotion is binary.** A paracentric Best keyway and a Kaba radial
  profile cannot both be exactly one rank of access cost. 3.7 is the sanctioned
  route if that proves out.
**The critical path for Section 3 is two bench tests. Nothing else.**
Protocols, decision rules and pre-registered costs: **`OLRS_bench_tests.md`**.

1. **BT-1 — does the interactive element give feedback?** Settles the blocker
   row. Moves four locks between 28 and 19 — Mul-T-Lock, Bricard Chifral, DOM ix
   6 sr, TESA TK100. **Crosses no title gate either way**, so it buys correctness,
   not a re-issue. The pin-in-pin merge question is already settled (3.5).
2. **BT-2 — does a trap reset the rest of the stack?** (3.6c) The only open item
   that can change the seven ranks — and if it does, **it re-spaces all of them
   from sevenths to eighths.** Every published score moves, mean −3, worst −8.
   The threshold is fixed in the protocol before the data exists, precisely
   because the cost is asymmetric.

Every other open item is a catalogue argument, a scoping fact, or a governance
decision. **The formula is not waiting on more data about tags.**

Also still open, and unchanged:

- Bitting, tolerances and wear remain outside the formula.

---

## 3.9 Knock-on: title gates

Mul-T-Lock moving 24 → 28 is the only change to a gate-relevant score, and it
crosses no threshold. The v2.1 gates stand. Note that if the blocker claim in
3.5 fails live verification, the score drops to 19 — which still crosses no
gate, so the ladder is insensitive to that dispute either way.

| Title | Points | Lock gates |
|---|---:|---|
| Apprentice | 0 | — |
| Journeyman | 70 | 1 lock ≥ 12 |
| Craftsman | 180 | SPP only, 2 mechanism classes |
| Candidate Master | 320 | 1 gut proof |
| Federated Master | 500 | 3 locks ≥ 38 |
| International Master | 720 | 2 locks ≥ 52 |
| Grandmaster | 920 | 3 locks ≥ 55, 1 lock ≥ 68 |

Best-15 applies. Refit after the first 40 scored locks.

**If the walk in 3.4 is ever reopened and ASSA 700 or ASSA Twin take the
demotion, the whole mid-scale shifts and these gates need re-cutting.** That is
why the walk is published rather than assumed.

---

## 3.10 Unchanged

Best-15, duplicate cap, product-line cap, evidence checklist, tiered
verification, live chapter verification, governance, changelog, recalibration
threshold. Level 3 is **Craftsman**; the breadth requirement is **mechanism
class**, leaving "family" for product lines.

Gutting stays in Section 5:

> Gut when the lock can be gutted and LDS ≥ 38. If the lock cannot be gutted,
> require live verification or two-angle continuous video instead of a score
> penalty.

---

## 3.11 Top of scale (unchanged from v2.2)

Maximum in the corpus is 72; LDS 100 needs 23 bits. The top 28 points are
**reserved, not miscalibrated.** LPU's Black 5 tier holds eight locks and only
NATO Mersey 14-lever is coded here. The others — Fichet F3D outer, both Kromer
Protectors, Mersey 10-lever, Western Electric 30B and 30C, Yuema 750 / Forte
Enigma — are uncoded and several are plausibly harder. Rescaling the span to fill
the band today would have to be undone the first time a Kromer gets a worksheet.
