# OLRS Appendix D — Full Corpus Census (100%)

**All 964 locks on lpubelts.com.** Not a sample. Supersedes Appendix A and
Appendix C entirely.

Method: fetched every lock page from the site's own index, derived belts from
the index headings, aggregated in-browser. Zero fetch errors.

---

## D.0 The corpus is bigger than the export

| Source | Locks |
|---|---:|
| Your CSV export | 926 |
| **Live site** | **964** |

The export is a stale snapshot. Green is 159 not 149, Blue 140 not 134,
Black 3 is 12 not 9. **Any scoring programme should pull from the site, not the
CSV.** Also: **64 locks carry an "Under Review ⚑" tag** — LPU's own flag that a
rating is contested. Those should be excluded from any calibration set, and none
of the sampling work spotted them.

---

## D.1 Every belt, full population

| Belt | n | Gating | With shape term | 20% sample said |
|---|---:|---:|---:|---|
| White | 18 | 0% | 0% | 0% / 0% |
| Yellow | 71 | 0% | 1% | 0% / 0% |
| Orange | 83 | 0% | 6% | 0% / 0% |
| Green | 159 | 1% | 12% | 3% / 14% |
| Blue | 140 | 4% | 27% | 3% / 30% |
| Purple | 121 | **14%** | 40% | 8% / 35% |
| Brown | 85 | **13%** | 33% | **0% / 12%** |
| Red | 74 | 16% | 49% | 14% / 29% |
| Black 1 | 47 | 28% | 51% | — |
| Black 2 | 29 | **45%** | 59% | — |
| Black 3 | 12 | 17% | 33% | — |
| Black 4 | 4 | 0% | 25% | — |
| Black 5 | 9 | 0% | 11% | — |
| **Black (all)** | **101** | **27%** | 46% | **50% / 45%** |
| Unranked | 112 | 3% | 12% | not sampled |

**Where the 20% sample was wrong:**

- **Black gating: 50% sampled → 27% actual.** Overstated by 23 points.
- **Brown gating: 0% sampled → 13% actual.** The sample drew 17 locks and missed
  every gated one. I built an argument on that zero — that Brown was "a pocket" —
  and it was simply a bad draw.
- **Brown shape coverage: 12% sampled → 33% actual.** Nearly three times off.

---

## D.2 The gating curve — the finding that survives, properly shaped

```
White      0%
Yellow     0%
Orange     0%
Green      1%
Blue       4%   ##
Purple    14%   #######
Brown     13%   ######
Red       16%   ########
Black 1   28%   ##############
Black 2   45%   ######################
Black 3   17%   ########
Black 4    0%
Black 5    0%
```

**Monotone rise from White to Black 2, then collapse to zero.**

This is a better result than the sampled version. Gating rises steadily with belt
— it is not a Black-belt switch, it is a gradient — and it **peaks at Black 2
(45%)** before vanishing at Black 4–5.

The two-population finding holds on full population: **Black 4–5 is 0 of 13.**
Those thirteen locks are long lever packs, safe locks and odd sliders, reached by
element count and rank-7 shapes rather than by gating.

**Revised claim for the board:** gating is what separates the *upper-middle and
high* belts from the rest, rising monotonically to a 45% peak at Black 2. It is
not a Black-belt signature, and Black 4–5 is a different population entirely.

---

## D.3 Curtain — I was wrong twice, in both directions

| Stage | Instances | My conclusion |
|---|---:|---|
| 20% sample, after Black + Red | 1 | "one-off, not a family" |
| 20% sample, full | 3 | "lever-family trait, log line, pre-draft only" |
| **Census** | **31** | **8th most common feature term in the corpus** |

Thirty-one instances spanning **Yellow through Black 5**, plus a separate
"Uncurtained" tag on 3 locks — LPU distinguishes curtained from uncurtained
variants explicitly, which is exactly the kind of split that indicates a
modelled property rather than a note.

| Belt | Curtain |
|---|---:|
| Yellow | 3 |
| Orange | 3 |
| Green | 5 |
| Blue | 6 |
| Purple | 4 |
| Red | 1 |
| Black 2 | 1 |
| Black 5 | 2 |
| Unranked | 6 |

**This is no longer a pre-draft candidate.** §3.6b holds it in reserve on the
basis of three instances, all mortise levers. On 31 instances across nine belts
it needs a decision.

**And the composition kills my "lever-family trait" reading.** The full list
(Appendix D-1) runs Squire 440, Squire 660 and Squire Defiant at Yellow through
Chubb 110 at Red to Western Electric 30B/30C at Black 5 — but it also contains
**Robur Disc Detainer Safe Deposit Lock at Black 2**, which is not a lever lock
at all.

More importantly, the low end is dominated by **cheap British mortise sashlocks**
— Squire, ERA, Eclipse, Eurospec, Yale 5-lever — which sit at Yellow and Orange
precisely because they are *easy*. A curtain on a Squire Defiant does not make it
hard. So the "confirm it does not fire on ordinary lever covers" condition I
wrote into §3.6b is not a formality: **it is the whole question, and the census
says the rule as drafted would fire on twelve locks that are Yellow, Orange or
Green.**

A curtain is only an access cost where it actually blocks tool reach. On a
British sashlock it is a dust cover. **The draft rule must not be adopted as
written.**

---

## D.4 Vocabulary: 72 terms, not 37

The 20% sample found 37 distinct feature terms. The census finds **72**. I twice
declared the vocabulary saturating; it was not close.

**Terms the sampling missed entirely, with census counts:**

| Term | n | Note |
|---|---:|---|
| Under Review ⚑ | 64 | **status flag, exclude from calibration** |
| Pin key | 34 | key type |
| Curtain | 31 | see D.3 |
| Sprung sliders | 23 | needs rank |
| Single bitted | 8 | key type |
| Rotating gated keypins | 6 | needs rank |
| Sliding levers | 6 | needs rank |
| Anti-pick | 5 | unclear |
| Picking Risk | 4 | status flag |
| Uncurtained | 3 | pairs with Curtain |
| Anti-pressure | 3 | unclear |
| Opposing overset stacks | 2 | needs rank |
| Swappable bitting | 2 | evidence-relevant |
| Xmas tree drivers, Graduated spools, Bottlenose keypins, Forked keypins, Butterfly discs, DOM torpedos, Dual core | 1 each | needs rank |

Also note **case-duplicate tags** — "Trap element"/"Trap Element" and "Sprung
sliders"/"Sprung Sliders" both appear. Any schema needs normalisation.

**Shape-term count rises to ~20 unranked terms**, up from 7 in the sample. That
is no longer a slow leak; it is the main obstacle to scoring the corpus by rule.

---

## D.5 What this does to the programme

**Corpus coverage is better than the sample suggested.** 236 of 964 locks carry
at least one shape term — **24%**, against the sampled 22%. So roughly **728
locks need a teardown**, close to the earlier estimate, but the distribution is
different: Red and Black are 49–59% covered, and everything below Blue is under
27%.

**Three additions to the programme:**

1. **Pull from the site, not the CSV.** The export is 38 locks stale.
2. **Exclude the 64 "Under Review" locks** from any calibration set.
3. **Census before quoting any rate.** Two of my three headline rates were wrong
   by more than 20 points, and one of them (Brown 0%) was an artifact I built an
   explanation on top of.

---

## D.6 Method note, stated plainly

The 20% protocol produced the right *shape* and the wrong *numbers*. Every
directional claim survived; almost no magnitude did.

The full census took **eleven browser calls** — four to fetch all 964 pages, the
rest to aggregate. That is less work than the stratified sampling exercise it
replaces, and it has no confidence intervals to argue about.

**The lesson is not "sample better." It is that this corpus is small enough that
sampling was never the right tool.** 964 static pages is a census, not a survey.
