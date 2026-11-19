# OLRS Section 4 — Picker Rating (revised)

Replaces Section 4 of the v1.0 framework. Fixes three collisions carried since
the first draft: the method requirement that made Grandmaster unreachable, the
title-name inversion, and the two meanings of "family".

Section 3 (LDS v2.3) is unchanged by this revision.

---

## 4.0 What changed and why

| # | Collision in v1.0 | Fix |
|---|---|---|
| **2** | **"SPP only" from Master upward, while Grandmaster requires five mechanism classes.** You cannot single-pin-pick a disc detainer or a slider — there are no pins. As written, the top title was unreachable by anyone obeying the rules. | §4.3 replaces "SPP only" with **one at a time** — one pin, lever, disc or slider at a time — defined for each mechanism class. |
| **1** | **"Master" at level 3 sat below "Candidate Master" at level 4.** *Candidate* implies not-yet. | Level 3 is **Craftsman**, completing the trade arc before the chess titles begin. |
| **4** | **"Family" meant product line in the duplicate cap and mechanism type in the breadth requirement.** | Product line stays **family**. Breadth is **mechanism class**. |
| *5* | *"Points are cumulative and never decrease" contradicted best-15.* | *Corrected in §4.2 — flagged as beyond the requested scope, revert if unwanted.* |

---

## 4.1 Titles

| Title | Points | Min opens | Mechanism classes | Also requires |
|---|---:|---:|---:|---|
| Apprentice | 0 | 1 | 1 | any non-destructive method |
| Journeyman | 70 | 3 | 1 | 1 lock scored 12+ |
| **Craftsman** | 180 | 5 | 2 | one at a time from here up (§4.3) |
| Candidate Master | 320 | 8 | 2 | 1 gut-and-reassemble proof |
| Federated Master | 500 | 10 | 3 | 3 locks scored 38+ |
| International Master | 720 | 12 | 4 | 2 locks scored 52+ |
| Grandmaster | 920 | 15 | 4 of 6 | 3 locks scored 55+, 1 lock scored 68+ |

**This is the authoritative title table.** Every other document copies it.

**International Master and Grandmaster cannot be earned yet.** The 16 scored
locks total 622 points across a best 15; see §3.9 of the scoring rules.

Point bands are the rescaled draft from §3.9, pending refit after the first 40
scored locks.

## 4.2 How points are earned

Each verified open awards points equal to that lock's LDS.

**A picker's rating is the sum of their best 15 scored locks.** It is not a
running total. Adding a lock that scores below your current 15th changes nothing;
adding one above it displaces the lowest. A rating can therefore only rise, but
it is a top-15 sum, not an accumulation — the v1.0 phrase "cumulative and never
decrease" described a different system and is withdrawn.

**Duplicate cap.** Same lock model: 1st instance 100%, 2nd 50%, 3rd+ 0%.

**Family cap.** Within one **product line** — all Master Lock #1–#8, all ABUS 55
series — only the two highest-scoring instances count. "Family" means product
line and nothing else in this document.

---

## 4.3 Method: one at a time

> **One pin, lever, disc or slider at a time — and you decide when each one sets.**
> That is the whole test. It is about how the parts get set, not about which
> tool you hold.

Single pin picking is the model. v1.0 said "SPP only," which is a pin-tumbler
sentence applied to a corpus where the hardest locks have no pins. "One at a
time" is the same rule stated so it also covers levers, discs and sliders.

### What counts, per mechanism class

| Mechanism class | One at a time means | Does **not** count |
|---|---|---|
| **Pin tumbler** | Each pin set individually to the shear line | raking, bumping, jiggler/tryout keys |
| **Dimple** | Each element set individually, either row | raking, foil decoding |
| **Lever** | Each lever set to its own gate, fence clearing progressively | overlifting the pack to a common position |
| **Disc detainer** | Each disc rotated to its gate against the sidebar | tension-only spinning, forced rotation |
| **Slider** | Each slider set individually | raking, comb, foil impressioning |
| **Wafer** | Each wafer set individually | jiggler/tryout keys |

**Magnetic elements are exempt**, because there is nothing to set one at a
time — a magnetic rotor gives no state until the whole set is correct.
On a hybrid lock, the non-magnetic elements must still be set one at a time.
A **pure magnetic lock earns points but does not count toward the mechanism-class
breadth requirement**, because it cannot demonstrate the skill that requirement
exists to test.

### Methods that never count toward Craftsman and above

| Method | Why |
|---|---|
| Raking, as the way the lock was opened | sets many parts at once, by chance |
| Pick guns, electric picks, bump keys | one motion sets everything |
| Combs, jigglers, tryout keys | skip the puzzle |
| **Lishi-style 2-in-1 pick/decoder tools** | excluded by rule, even though they work one part at a time |
| Impressioning, decoding, bypass | open the lock, but are not picking |

These opens still earn their points. They cannot be used to meet the method
requirement.

### The reset rake — allowed

**A rake pass before the pick begins is allowed**, to show that no pins were
pre-set. It proves the lock started from a clean state. After the reset rake the
open itself must be done one at a time. If the lock opens during the rake, it is
a raked open.

### Tools: judged by what they do, not who made them

**Specialty and hand-made tools are allowed at every title level**, and a tool
you made yourself is judged exactly like a bought one: if it sets one part at a
time it counts, if it sets them all at once it does not. There is no generic way
to pick an Abloy, a BiLock or a Fichet, and several locks in the list have no
commercial tool at all.

| Tool class | Examples | Permitted |
|---|---|---|
| Standard | hooks, deep curves, tensioners | yes |
| Mechanism-specific | disc picks, bi-picks, dimple picks, lever picks, curtain picks | yes |
| Hand-made or modified | shop-ground disc tools, custom tensioners, one-off lever tools | yes |
| Purpose-built for one lock | a tool made for that model and no other | yes, with photographs |
| Lishi-style 2-in-1 pick/decoders | — | **no**, for Craftsman and above |

**Declaration requirement.** The submission records the tools used. Hand-made
tools are photographed and briefly described — enough that another picker could
recognise the type, not enough to constitute a manufacturing guide.

**What tool declaration is for.** It is not a difficulty input. Declaration
exists so a verifier can confirm the open was done one at a time.

**Making a tool is never a requirement for a title.** OLRS rates picking, not
craft.

### Access constraint

Tools must reach the elements through the keyway or the mechanism's normal access
path. Drilling, disassembly in place, and removal of the core to work it
externally do not count regardless of what tool is used. Bench gutting
for *verification* is a separate matter and is governed by Section 5.

### Where the method requirement applies

| Title | Method |
|---|---|
| Apprentice, Journeyman | any non-destructive method, declared |
| **Craftsman and above** | **one at a time**, per the tables above |

Raking a level-3 lock still earns its points toward the total. What it cannot do
is satisfy the method gate for Craftsman or higher, so at least the counting 15
must be one-at-a-time opens once you are claiming Craftsman.

---

## 4.4 Mechanism classes

For the breadth requirement, the recognised classes are:

1. Pin tumbler
2. Dimple
3. Lever
4. Disc detainer
5. Slider
6. Wafer

Six classes. Grandmaster requires four of six.

**Magnetic is not a class** for breadth purposes (see §4.3). **Sidebar is not a
class** — §3.3.F treats a sidebar as a gated second row on whatever mechanism it
sits on, and v1.0 listing it separately double-counted the same physical fact.

### Why four of six, not five

Counts from the full 964-lock census (Appendix D):

| Class | Locks catalogued | Scoreable from published detail |
|---|---:|---:|
| Pin tumbler | 438 | 80 |
| Dimple | 251 | 63 |
| Lever (incl. lever/sidebar) | 109 | 46 |
| Slider | 74 | 53 |
| Disc detainer | 37 | 16 |
| Wafer | 24 | 2 |

With five of six required, almost everyone spends their one skip on wafer — which
makes disc detainer compulsory for every Grandmaster, and in practice that means
buying an Abloy. That is a purchase requirement, the same objection that removed
tool class from the LDS.

Four of six still demands genuine breadth — nobody reaches it on pin tumblers
alone — without making the top title depend on owning one particular lock.

**Revisit** once the teardown programme scores more disc detainers and wafers;
the thinness reflects what has been documented, not necessarily what exists.

*An earlier draft of this section gave wafer as 0 and disc detainer as 12. Those
came from a name-matching shortcut and were wrong; the figures above are from the
census mechanism field.*

---

## 4.5 What this does not change

Sections 5 (evidence), 6 (governance) and 7 (calibration) are untouched and
still carry the v1.0 text. Section 5 in particular still needs the gutting rule
from §3.10 folded in:

> Gut when the lock can be gutted and LDS ≥ 38. If the lock cannot be gutted,
> require live verification or two-angle continuous video instead of a score
> penalty.

**Known open item.** These point bands were rescaled arithmetically from v1.0's,
not derived. They should be refit once 40 locks are scored, per Section 7 — and
the mechanism-class minimums in §4.1 have never been checked against whether
enough scored locks will exist in each class to make them satisfiable. On current
data, disc detainers and wafers are thin.
