# Objective Locksport Rating System (OLRS)

**Framework v2.0** — rebuilt around LDS v2.3. Supersedes the v1.0 framework
entirely.

*Proposed for TOOOL stewardship. Prepared by Connor Haft
(connor.haft@toool.us).*

> **Status: draft for Board review. Not yet a standard.**
> The scoring formula is frozen at v2.3 pending two bench tests. Title
> thresholds are provisional and unfitted. Sixteen locks have full worksheets;
> the rest of the corpus does not.

---

## 0. What this is, in plain language

Pick a lock, and you are searching. Each probe tells you something, and
sometimes it takes away something you already had — a false set can drop pins
you had already placed.

**OLRS measures how much of that searching a lock costs.** Not how many parts it
has. Not how expensive it is. How much work.

Two numbers:

- **Lock Difficulty Score (LDS), 0–100.** A property of the lock, computed from
  what is physically inside it.
- **Picker Rating.** Earned by opening locks with known LDS values.

**The one number to remember: five LDS points is double the work.** A 40 is
twice as much searching as a 35, and a 50 is four times a 40. The scale is
logarithmic because picking work is exponential — that is the whole reason v1.0's
additive point system had to be replaced.

Everything else in this document is detail.

---

## 1. Why this exists

The [LPU Belt Ranking System](https://lpubelts.com/) is the dominant framework
in locksport, and it has served the community well as a motivational and
educational tool. As a *neutral competition standard* it has structural limits:

| Limitation | LPU | Concern |
|---|---|---|
| Lock difficulty | Community consensus, no published formula | Not reproducible by a third party |
| Ranking criteria | Mixed — picking plus mentoring, challenge locks, toolmaking, talks | Measures community participation alongside skill |
| Verification | Moderator judgement | Depends which moderator reviews |
| Metaphor | Karate belts and Dan ranks | Implies a hierarchy unrelated to locks |

**OLRS solves one narrower problem: objective, auditable lock difficulty.** It is
not a replacement for a community. It is a measurement standard a nonprofit can
govern in the open.

### What "objective" claims, and what it does not

OLRS is objective in a specific and limited sense: **every input is countable or
inspectable, and every published score ships the inputs that produced it.** A
rating can only be contested by naming an input, which means it can be checked.

It does **not** claim to be a perfect measure of true difficulty. Tolerances,
bitting and wear affect real picking and are outside the formula. One judgement
call remains inside it — see §3.4. Say "objective, auditable and formula-driven,"
never "correct."

---

## 2. Overview

### Seven titles

| Title | Points | Min opens | Mechanism classes |
|---|---:|---:|---:|
| Apprentice | 0 | 1 | 1 |
| Journeyman | 70 | 3 | 1 |
| Craftsman | 180 | 5 | 2 |
| Candidate Master | 320 | 8 | 2 |
| Federated Master | 500 | 10 | 3 |
| International Master | 720 | 12 | 4 |
| Grandmaster | 920 | 15 | 4 of 6 |

No belts, no colours, no Dan system. The trade titles run Apprentice →
Journeyman → Craftsman; the chess titles take over above that.

> **"Federated Master"** replaces "FIDE Master" to avoid trademark exposure.
> **"Craftsman"** sits at level 3 because "Candidate Master" above a plain
> "Master" reads backwards — *candidate* implies not-yet.

**These thresholds are provisional.** They were rescaled arithmetically when the
formula changed, not derived. See §7.

### Two independent scores

1. **LDS** — 0–100, a property of the lock (§3).
2. **Picker Rating** — the sum of a picker's best 15 scored opens (§4).

---

## 3. Lock Difficulty Score

**Full specification: `OLRS_LDS_v2.3.md`.** This section is the summary a Board
member needs; the specification is what a scorer uses.

### 3.1 The idea

Difficulty is the number of probe operations needed to resolve the lock's
internal state. Three things drive it:

1. **How many discrete states exist** — element count and positions per element.
2. **How much one probe tells you** — a standard pin gives a clean answer; a
   false gate gives a convincing lie.
3. **Whether finished work survives the next probe.** This is the one most
   models miss, and it is why security pins matter. A false set does not merely
   cost you a probe — it can discard the pins you had already set. That is
   exponential in element count, and it is where the entire dynamic range of the
   scale comes from.

### 3.2 Why v1.0 had to be replaced

v1.0 added capped point buckets: Base + Security Features + Element Count +
Complexity. It was transparent, and it was structurally wrong.

**Adding points cannot express "this feature throws away your progress."** The
consequence was visible in v1.0's own examples: Kaba Penta and Abloy Protec2 both
scored **95**, for locks that are mechanically nothing alike. Eight of thirteen
example locks scored 13–41, five scored 84–95, and **nothing at all landed
between 41 and 84.**

Under v2.3 those two locks are **39 and 68** — one is a long holdable pin stack
behind a difficult keyway, the other a tightly coupled disc pack with a
controller. The separation is the formula working.

### 3.3 The four inputs

| Input | What it is |
|---|---|
| **Positions per element** | How many discrete depths or angles each part can occupy |
| **Element count** | How many parts must be set, per row |
| **Shape** | The worst shape present, on a seven-rank ladder from standard to nothing-to-sense |
| **Rows** | One row, rows you can hold separately, or rows a single bar checks together |

Plus three family rules and a blocker row. Full detail in the specification.

### 3.4 Worst-wins: the conservative row rule, defended

**A row is scored by the nastiest shape it contains.** One false gate among nine
standard pins makes the row a false-gate row.

This will be challenged, so state the reasoning rather than leaving it implicit:

> The row's cost is governed by its worst failure mode, because that failure
> mode can destroy work done on every other element in the row. A single false
> gate can drop the eight standard pins you had already set. Averaging the row
> would price a lock as though its worst element were diluted by its easiest
> ones, when the mechanism does the opposite.

It is deliberately **conservative** — it can only overstate a row, never
understate it — and it is the simplest rule that cannot be gamed by adding
easy elements. A manufacturer cannot lower a score by padding a lock with
standard pins.

*Where this is wrong:* a lock with one false gate and nine standard pins is
scored identically to one with ten false gates. The formula's `n` term partly
compensates, but not fully. This is a known conservative bias, not a hidden one.

### 3.5 The one remaining judgement call

Shape weights are derived from **rank position alone** — seven classes, evenly
spaced from full information to none. No weight is hand-chosen, and the blocker
row's value falls out of the formula rather than being asserted.

What remains a modelling choice is `q = (1 + f) / 2`, which converts "how much a
probe tells you" into "how likely your progress survives." It is one function,
not twelve feature weights, and it should be fitted against recorded opening
times once data exists.

### 3.6 Reference scores

| Lock | LDS |
|---|---:|
| Master Lock #5, ABUS 55/30 | 2 |
| PACLOCK 90A | 12 |
| ASSA 700 *(barrel + countermilled variant)* | 24 |
| Mul-T-Lock Interactive | 28 |
| Abloy Classic (9 disc) | 38 |
| Kaba Penta (17 pin) | 39 |
| Fichet 450 (8 lever, 0 mastered) | 52 |
| ASSA Twin 6000 | 55 |
| EVVA 3KS · BiLock 12-slider unmastered | 62 |
| Abloy Protec2 | 68 |
| NATO Mersey (14 lever) | 72 |

Sixteen full worksheets: `OLRS_worksheet_pack.md`.

### 3.7 Why nothing scores above 72

**The top 28 points are reserved, not miscalibrated**, and this should be said
before anyone asks.

The corpus contains locks that have never been scored and are plausibly harder
than anything in the table — Kromer Protector, Fichet F3D outer cylinder,
Western Electric 30C, Yuema 750. Rescaling the scale to fill the top band today
would have to be undone the first time one of them gets a worksheet.

A scale that reaches its ceiling on the first pass has no room for the next
generation of locks. This one has room on purpose.

---

## 4. Picker Rating

**Full text: `OLRS_section_4_v2.md`.** Summary:

- A rating is the **sum of the best 15 scored opens**. Not a running total.
- **Duplicate cap**: same model — 1st 100%, 2nd 50%, 3rd+ zero.
- **Family cap**: within one product line, only the two highest count. "Family"
  means product line and nothing else in this framework; breadth is measured in
  **mechanism classes**.

### Method: one at a time

From Craftsman up, opens must be done **one pin, lever, disc or slider at a
time — and you decide when each one sets.** Single pin picking is the model; the
rule is worded this way because the hardest locks have no pins. (v1.0 said "SPP
only" while also requiring five mechanism classes, which made the top title
unreachable.)

- **Never counts:** raking as the way the lock was opened, pick guns, bump keys,
  combs, jigglers, Lishi-style 2-in-1 pick/decoders, impressioning, decoding and
  bypass. These opens still earn points.
- **Reset rake allowed:** a rake pass before the pick begins, to show no pins
  were pre-set. If the lock opens during the rake, it is a raked open.
- **Specialty and hand-made tools are allowed at every level** and judged by what
  they do, not who made them. Tools are declared so a verifier can confirm the
  open was one at a time. Making a tool is never a requirement for a title.

---

## 5. Evidence

Unchanged from v1.0 except the gutting rule, which contradicted itself.

| Requirement | Detail |
|---|---|
| Lock not in use | Evidence shows it is not protecting anything |
| Factory pinning | Unless declared and scored as custom |
| Keyway visible | Identifiable in frame |
| Open state | Core turned without a key |
| Tools visible | Entering through normal access |
| Method declared | Per §4 |
| Continuous video | Craftsman and above, single take |

**Gutting — corrected.** v1.0 required gutting for locks scoring 60+ *and*
applied a 0.85 penalty to non-guttable locks, which made a non-guttable 60+ lock
unverifiable. The penalty is removed from the LDS entirely — a sealed padlock is
not easier to pick, it is harder to audit, and those are different axes.

> **Gut when the lock can be gutted and LDS ≥ 38. If it cannot be gutted,
> require live verification or two-angle continuous video instead of a score
> penalty.**

Verification tiers scale with LDS: photo below 38, continuous video to 55, video
plus two independent verifiers above that.

---

## 6. Governance and IP

### Proposed structure

| Component | Owner |
|---|---|
| OLRS standard — titles, thresholds, evidence rules | Joint: creator + TOOOL US |
| Scoring formula (LDS v2.3) | Joint; TOOOL may amend through the Rating Committee |
| Lock database | TOOOL US |
| Future software platform | Creator, with a perpetual royalty-free licence to TOOOL |

Roles, appeals and change control as in v1.0. Every formula and score change is
logged with version, date, reason and source.

### Independence from LPU — stated accurately

v1.0 claimed OLRS scores are "independently derived … not copied from LPU belt
classifications." **That claim needs narrowing to stay true.**

**What is independent.** The formula is derived from mechanism reasoning and
information theory. No LPU belt value appears in any calculation. The shape
ladder, the composition rule and the blocker row were built from how locks fail,
not from how they are ranked.

**What is not.** LPU's belt ordering was used throughout development as the
**validation target** — the model was revised repeatedly to reduce disagreements
with it, and the lever and disc-detainer rules were changed specifically because
LPU's ordering said they were wrong. Every reference worksheet carries an LPU
belt for comparison.

That is legitimate methodology and it is not copying, but **it is not
independence either**, and the framework should not claim more than it can
defend. The accurate statement:

> OLRS's formula is independently derived from mechanism characteristics. LPU's
> published belt ordering was used as an external sanity check during
> development, and disagreements with it are published rather than resolved.
> OLRS lock scores are produced from teardown or manufacturer specification, not
> from LPU data.

**Operational consequence.** LPU material may be used to *identify candidate
locks* — a list of names. It may **not** supply inputs to a published LDS. Every
score in the official database must trace to a worksheet citing a teardown or a
manufacturer specification. The corpus census (Appendix D) is **external
comparative research about LPU's catalogue**, not an OLRS source database, and
must be labelled that way wherever it appears.

The LPU Belt Explorer is released under The Unlicense, so there is no
*legal* obstacle. The independence question is about credibility, and it is the
harder one.

---

## 7. Calibration and versioning

LDS v2.3 is the current formula version. Scores are v1 of the database.

**Recalibration requires opening data, not worksheets.** A score is provisional
until real attempts exist against it: at least **20 verified opens per lock**,
recording method, tools and time. Worksheets establish what is inside a lock;
only opening data establishes what it costs.

**The title thresholds in §2 are the weakest numbers in this framework.** They
were rescaled arithmetically when the formula changed and have never been fitted
to anything. They need refitting against scored locks **and** verified opening
records — 40 worksheets alone is not enough to set a gate that governs whether
someone is called a Grandmaster.

Two bench tests gate the formula itself (`OLRS_bench_tests.md`). Until both
report, v2.3 is frozen.

---

## 8. Comparison

| Dimension | LPU | OLRS |
|---|---|---|
| Governance | Community consensus | Nonprofit board + rating committee |
| Metaphor | Martial arts belts | Trade and chess titles |
| Levels | 9 belts + 10 Dan | 7 titles |
| Lock difficulty | Consensus | Published formula, 0–100 |
| Criteria | Picking + mentoring + crafting + community | Picking only |
| Verification | Moderator judgement | Checklist, tiered |
| Transparency | Opaque | Formula, worksheets and disagreements published |
| Farming | Implicit | Best-15, duplicate cap, product-line cap |
| Breadth | None explicit | Mechanism-class minimums |

---

## 9. Quick reference

```
APPRENTICE              0      1 open,  1 class
JOURNEYMAN             70      3 opens, 1 class
CRAFTSMAN             180      5 opens, 2 classes, one at a time from here up
CANDIDATE MASTER      320      8 opens, 2 classes, 1 gut proof
FEDERATED MASTER      500     10 opens, 3 classes
INTERNATIONAL MASTER  720     12 opens, 4 classes
GRANDMASTER           920     15 opens, 4 of 6 classes

Lock gates: Journeyman 1 lock 12+ · Federated 3 locks 38+ ·
International 2 locks 52+ · Grandmaster 3 locks 55+ and 1 lock 68+

Rating = sum of your best 15.  2nd of a model = 50%, 3rd = 0.
5 LDS = double the work.  Top of the scale is reserved for locks not yet scored.
No belts. No Dan. Picking only.
```

---

## Document set

| Document | Contents | Status |
|---|---|---|
| **This framework** | Sections 1–9 | draft |
| `OLRS_LDS_v2.3.md` | Scoring specification | frozen pending bench tests |
| `OLRS_section_4_v2.md` | Picker rating, full text | draft |
| `OLRS_worksheet_pack.md` | 16 worked locks | reference core |
| `OLRS_bench_tests.md` | BT-1, BT-2 protocols | awaiting execution |
| `OLRS_full_census.md` (App. D) | LPU corpus census, 964 locks | **external comparative research** |
| `OLRS_sample_records.md` (App. B) | Sampling raw records | superseded by App. D |
| `OLRS_scoring_worklist.md` (App. E) | Locks LPU documents well enough to study | **research aid, not a score source** |

### Still outstanding

- **International Master and Grandmaster cannot be earned yet** — the 16 scored
  locks total 622 points; about ten more worksheets at 55+ are needed
- Two bench tests (§3, `OLRS_bench_tests.md`)
- Title thresholds fitted against opening data (§7)
- 22 shape terms without ranks — roughly 111 locks unworksheetable until resolved
- Infographic and IP agreement updated to v2.3 naming and thresholds
- Sections 5–8 reviewed by someone other than their author
