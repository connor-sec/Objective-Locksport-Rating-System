# OLRS Bench Test Protocols — BT-1 and BT-2

**These are the entire critical path for Section 3.** Every other open item is a
catalogue argument, a scoping fact, or a governance decision. Both tests need a
lock on a bench; neither can be settled by more data about tags.

Both are **pre-registered**: the model change that follows from each outcome is
fixed here, before the data exists. That is deliberate. BT-2 in particular is
expensive if it goes one way, and the threshold must not be chosen after seeing
the result.

---

# BT-1 — Does the interactive element give feedback?

## The question

§3.3.G prices a rest-state gate as a blocker row (`n=1, s=2, f=0`, `P=4`). That
is legal **only if the element gives no information until the rest of the lock is
correct.** If a picker can feel and set it the way a pin is set, it is not a
gate — it is another element, and it belongs in `n`.

## Locks

Four carry the "Interactive element" tag. **Test at least two, from different
manufacturers**, or the result is about one product line rather than a part type.

| Lock | Belt | Priority |
|---|---|---|
| Mul-T-Lock Jr / Classic / Interactive (5-stack SKU) | Purple | **primary** — this is the published 28 |
| Bricard Chifral / ABUS EP10 / CISA RS3 | Brown | **primary** — different maker |
| DOM ix 6 sr | Purple | secondary |
| TESA TK100 | Purple | secondary |

## Method — progressive pinning

1. **Gut and record.** Photograph the pinning. Note chamber count, driver types,
   and the interactive element's construction and rest position.
2. **Configuration A — element alone.** Reassemble with the interactive element
   active and **all pin stacks removed or shimmed to a single depth** so they
   cannot bind. Apply tension. Attempt to detect and set the element.
3. **Configuration B — element wrong, pins right.** Reassemble fully. Set every
   pin correctly, leave the interactive element unactuated. Apply tension.
4. **Configuration C — element right, one pin wrong.** Actuate the element, leave
   one pin unset.

## What to record

For each configuration, on each attempt:

- Is any counter-rotation detectable? Measure in degrees if a rig is available,
  otherwise record **yes / no / ambiguous**.
- Is the element's state distinguishable from "nothing there"?
- Number of probe attempts to resolve the element, if it resolves at all.

Minimum **10 trials per configuration per lock**, by at least **two different
pickers** who have not discussed results.

## Decision rule — fixed in advance

| Result | Reading | Model |
|---|---|---|
| **Config A gives detectable feedback** — the element can be found and set with the pins inert | It is addressable independently. **Not a gate.** | Fold into `n`. Mul-T-Lock → **19**. Blocker row removed for all four locks. |
| **Config A gives nothing, and Config B is indistinguishable from Config C** | No information until everything else is right. **Gate confirmed.** | Blocker row stands. Mul-T-Lock stays **28**. §3.3.G unchanged. |
| **Mixed across the two primary locks** | It is a per-product feature, not a part type | Blocker row is decided **per lock on its worksheet**, and §3.3.G gains a sentence saying so. |
| Ambiguous on >30% of trials | Test failed, not the model | Re-run with a torque rig. Do not report a result. |

**Scope of the answer.** BT-1 moves four locks by 9 points each and **crosses no
title gate**, so the ladder is insensitive either way. This test buys
correctness, not a re-issue.

---

# BT-2 — Does a trap reset the stack?

## The question

A trap is currently scored at **rank 6**, identical to a false gate, on the
argument that "punishes a wrong probe" describes a false gate until proven
otherwise. The census found **17 instances**, which earns the question an answer
but does not answer it.

The discriminator is narrow and specific: **does triggering a trap discard
elements that were already correctly set?**

## Locks

| Lock | Belt | Tag |
|---|---|---|
| EVVA DPI (pin-tumbler version) | Blue | Trap element |
| EVVA DPX (pin-tumbler version) | Blue | Trap element |
| Lucznik LC / GTV MPS / Mila Evo | Blue | Trap element |
| ABUS Bravus 1000/2000/3000 | Blue | Trap element |

Four locks, two manufacturers minimum.

## Method

1. **Set `n−1` elements** and verify each is set by counter-rotation. Record the
   count.
2. **Deliberately trigger the trap** on the remaining element.
3. **Immediately re-probe every previously set element**, in order.
4. **Record how many were lost** — that is the measurement.

Repeat **20 times per lock**. Vary which element is left for last across trials,
because a trap that only dumps its neighbours is a different finding from one
that dumps the whole stack.

## What to record

- `k` = elements lost per trap trigger (0 to `n−1`)
- Whether loss is positional (neighbours only) or global
- Whether the trap is detectable *before* triggering it

## Decision rule — fixed in advance

| Result | Model |
|---|---|
| **mean `k` = 0** — trap fails only its own probe | It is a false gate. **Rank 6 stands. No change to Section 3.** |
| **mean `k` ≥ 1**, global | Distinct failure mode. Trap becomes **rank 7**, "nothing to sense" moves to rank 8, ladder re-spaces to eighths. |
| **mean `k` ≥ 1**, neighbours only | Not a rank. It is a modifier on `q` for that row, and needs its own derivation before anything is published. |
| 0 < mean `k` < 1 | **Rank 6 stands.** Below the threshold. Record the value and move on. |

## Pre-registered cost of Outcome B

**Adding one rank re-spaces the entire ladder from sevenths to eighths. Nothing
keeps its `f` except the two endpoints.**

| Shape | `f` now | `f` after |
|---|---:|---:|
| standard | 1.000 | 1.000 |
| serrated | 0.833 | 0.857 |
| spool | 0.667 | 0.714 |
| T-pin | 0.500 | 0.571 |
| barrel + countermilled | 0.333 | 0.429 |
| false gate | 0.167 | 0.286 |
| *trap (new)* | — | 0.143 |
| nothing to sense | 0.000 | 0.000 |

Every published score moves:

| Lock | Now | 8-rank | Shift |
|---|---:|---:|---:|
| EVVA 3KS | 62 | 54 | **−8** |
| BiLock 0-mastered | 62 | 54 | **−8** |
| Abloy Classic | 38 | 32 | −6 |
| Kaba Quattro | 47 | 41 | −6 |
| ASSA Twin 6000 | 55 | 49 | −6 |
| Kaba Penta | 39 | 34 | −5 |
| ASSA 700 | 24 | 21 | −3 |
| Kaba 8 3-row | 24 | 21 | −3 |
| Mul-T-Lock | 28 | 26 | −2 |
| NATO Mersey, Protec2, Fichet 450, Chubb 110 | — | — | 0 |

Mean shift **−3.1**, worst **−8**.

**Consequences to accept before running the test:** the 16-sheet worksheet pack
is reissued, the title gates in §3.9 are re-cut, and Appendix B and E annotations
are restated. That is the price of Outcome B, and it is why the threshold is
written down here rather than after.

**Note the asymmetry.** Outcome A costs nothing and is the more likely result.
Outcome B is expensive and should require the full 20 trials across two
manufacturers before it is accepted — a single lock showing stack loss is a
finding about that lock.

---

# Reporting

Both tests submit as a worksheet in the §3.4 format plus a results block:

```
Test:            BT-1 / BT-2
Lock + SKU:
Testers:         (two, independent)
Trials:
Rig or by feel:
Result per config / mean k:
Ambiguous trials:      / 
Decision rule triggered:
Photos:          gut, pinning, element detail
```

**Publish null results.** "Mean k = 0 across 80 trials" is the outcome that keeps
rank 6, and it is worth exactly as much as the alternative. A test that only gets
reported when it changes something is not a test.

## What neither test settles

- Whether the 22 unranked shape terms need ranks (§3.6d — catalogue work)
- Whether Kaba 8 is 2-row or 3-row (a separate teardown, §3.3.D criterion 1)
- Anything about tolerances, bitting or wear
- Whether the tension family belongs in the LDS — **already resolved, it does
  not** (§3.6c)
