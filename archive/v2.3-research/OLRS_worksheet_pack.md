# OLRS Worksheet Pack — 16 locks against v2.3 §3.3.D

Every number is computed from the recorded inputs by `mk_worksheets.py`.
Nothing in this document is typed by hand, including the composition labels.

**Purpose:** test whether the keyway demotion fires only on Kaba Penta or on
the radial-dimple class generally. Four Kaba variants plus the 2-row boundary
neighbour are included because LPU rates them separately while only pin and
row count change.

---

### Kaba Penta / Penta Cross, 15–20 pin

**Source:** LPU entry: 15–20 pins, 5 radial rows  
**LPU reference:** Black 1 (~level 6)  
**Composition:** holdable — merged, single row

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| merged pin rows (5 rows, one tensioner) | 17 | 5 | spool | T-pin | keyway −1 | 1,799 |

**Keyway test (§3.3.D):** **INCLUDE — criterion 1 only.** Elements on more than one wall, five rows. Criterion 2 is *not* claimed: a dimple pick is a class tool, which §3.3.D rules insufficient.

**P = 1,799 → W = 10.81 bits → LDS = 39**

---

### Kaba Quattro / experT, 21+ pin

**Source:** LPU entry: 21 or more pins  
**LPU reference:** Black 2 (~level 7)  
**Composition:** holdable — merged, single row

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| merged pin rows | 21 | 5 | spool | T-pin | keyway −1 | 5,717 |

**Keyway test (§3.3.D):** **INCLUDE — criterion 1 only.** Multi-wall, 4+ rows.

**P = 5,717 → W = 12.48 bits → LDS = 47**

---

### Kaba 8, 3-row, ≥9 pin

**Source:** LPU entry distinguishes 3-row ≥9 pin from the 2-row variant  
**LPU reference:** Purple (~level 4)  
**Composition:** holdable — merged, single row

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| merged pin rows | 10 | 5 | spool | T-pin | keyway −1 | 228 |

**Keyway test (§3.3.D):** **INCLUDE — criterion 1 only.** Three rows meets the boundary exactly.

**P = 228 → W = 7.84 bits → LDS = 24**

---

### Kaba 8, 2-row, <9 pin

**Source:** Same LPU entry, 2-row variant — the boundary neighbour  
**LPU reference:** Blue (~level 3–4)  
**Composition:** holdable — merged, single row

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| merged pin rows | 8 | 5 | spool | spool | — | 59 |

**Keyway test (§3.3.D):** **EXCLUDE.** Criterion 1 requires three rows or more. Two rows is not multi-wall access in the sense §3.3.D means. This sheet exists so the 3-row boundary has a documented neighbour rather than an assertion.

**P = 59 → W = 5.89 bits → LDS = 14**

---

### Kaba Micro

**Source:** LPU entry gives no pin or row count  
**LPU reference:** Green (~level 3)  
**Composition:** holdable — merged, single row

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| merged pin rows | 6 | 5 | spool | spool | — | 36 |

**Keyway test (§3.3.D):** **EXCLUDE pending teardown.** Criterion 1 needs 3+ rows.
  
**Unresolved at teardown:** Row count. If 3+ rows this becomes INCLUDE and the score moves 11 → 15.

**P = 36 → W = 5.16 bits → LDS = 11**

---

### Mul-T-Lock Jr / Classic / Interactive (Purple SKU, 5 stacks)

**Source:** Pin-in-pin telescopic, 5 chambers, spring-loaded interactive element in the plug  
**LPU reference:** Purple (~level 4)  
**Composition:** gated (multiplied)

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| pin chambers, inner pins merged into n | 10 | 5 | spool | spool | — | 93 |
| blocker row — interactive element (must be actuated before the plug turns) | 1 | 2 | none | none | — | 4 |

**Keyway test (§3.3.D):** **EXCLUDE.** Single wall; a standard hook reaches the elements. v2.2 wrongly demoted it and coded it as dimple s=5.
  
**Coding argument:** **Merge question: settled.** The test is not 'can the element be isolated' but 'does finished work survive the next probe'. All ten elements sit in one plug and one tension domain; outer and inner pins break at different heights so both are separately felt; once set both stay set. Merge is correct and the gated-inner-row reading (32) is rejected under §3.3.F.

**Blocker row: a falsifiable claim, not a settled input.** It is legal under §3.3.G only if the interactive element is a rest-state clutch giving no partial credit — same species as a Protec2 controller or a Fichet fence — and not merely one more pin that happens to be actuated by the key. **Test: no feedback until the plug is ready to turn.** If chapter video shows a picker feeling and setting it the way a pin is set, the blocker row comes off and this sheet scores 19. 28 sits between the earlier readings (18 merged, 32 gated), but was reached by pricing an identified part rather than by splitting the difference.

**P = 374 → W = 8.55 bits → LDS = 28**

---

### ASSA 700 (barrel + countermilled variant)

**Source:** 7 pin, gin drivers, matched countermilling, restricted section keyway. LPU splits this model: the spools-without-countermilling variant is a separate Blue-belt entry scoring 14  
**LPU reference:** Red (~level 5)  
**Composition:** holdable — merged, single row

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| pin row | 7 | 6 | barrel/countermilled | barrel/countermilled | — | 219 |

**Keyway test (§3.3.D):** **EXCLUDE.** Restricted section is depth and warding, not access denial. Single row, one wall, standard hook.

**P = 219 → W = 7.77 bits → LDS = 24**

---

### ASSA Twin 6000

**Source:** 6 pin barrel drivers + 5 side pins, sidebar-gated  
**LPU reference:** Black 1 (~level 6)  
**Composition:** gated (multiplied)

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| main pin row | 6 | 6 | barrel/countermilled | barrel/countermilled | — | 141 |
| side pin row | 5 | 4 | false gate | false gate | — | 118 |

**Keyway test (§3.3.D):** **EXCLUDE.** The side-pin row is already a gated row and that row IS the access cost; a keyway demotion on top double-counts one physical fact. Applied to the pin row alone it would give 61.

**P = 16,679 → W = 14.03 bits → LDS = 55**

---

### Abloy Classic

**Source:** 9 disc pack, discs false-gated as manufactured, no blocker  
**LPU reference:** Brown (~level 5)  
**Composition:** holdable — merged, single row

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| disc pack | 9 | 6 | false gate | false gate | disc floor→6 (no-op, already ≥6) | 1,588 |

**Keyway test (§3.3.D):** **EXCLUDE.** Disc family. Note the floor rule is a no-op here: production discs are already false-gated as found, so nothing is rewritten.

**P = 1,588 → W = 10.63 bits → LDS = 38**

---

### Abloy Protec2

**Source:** 11 disc pack, disc-blocking system, + controller  
**LPU reference:** Black 3 (~level 7)  
**Composition:** gated (multiplied)

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| disc pack | 11 | 6 | false gate | none | disc floor→6 (no-op, already ≥6), DBS −1 | 24,564 |
| blocker row — disc controller | 1 | 2 | none | none | — | 4 |

**Keyway test (§3.3.D):** **EXCLUDE, and the test cannot move this lock.** The pack is already at rank 7 via DBS; demoting rank 7 returns rank 7. No-op by construction, not a skipped test.

**P = 98,256 → W = 16.58 bits → LDS = 68**

---

### EVVA 3KS

**Source:** Two sidebar-scanned slider banks, 6 per bank  
**LPU reference:** Purple (~level 5) — scores above its LPU band  
**Composition:** gated (multiplied)

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| slider bank A | 6 | 4 | false gate | false gate | — | 209 |
| slider bank B | 6 | 4 | false gate | false gate | — | 209 |

**Keyway test (§3.3.D):** **EXCLUDE.** Both banks are already gated rows.
  
**Identical coding note:** Coded identically to BiLock 12-slider unmastered — same n, s, shape and gating, so the same 62. LPU places them in different bands. The model does not see a difference between them; that is a published claim, not an error to patch. The s=8 override is frozen for exactly this reason.

**P = 43,479 → W = 15.41 bits → LDS = 62**

---

### BiLock, 12 slider, 0 mastered

**Source:** Two gated slider banks, 6 per bank  
**LPU reference:** Black 2 (~level 6)  
**Composition:** gated (multiplied)

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| front bank | 6 | 4 | false gate | false gate | — | 209 |
| rear bank | 6 | 4 | false gate | false gate | — | 209 |

**Keyway test (§3.3.D):** **EXCLUDE.** Both banks already gated.
  
**Identical coding note:** Coded identically to EVVA 3KS — same n, s, shape and gating, so the same 62. LPU places them in different bands. The model does not see a difference between them; that is a published claim, not an error to patch. The s=8 override is frozen for exactly this reason.

**P = 43,479 → W = 15.41 bits → LDS = 62**

---

### Kwikset / Schlage 5-pin residential

**Source:** Cheap paracentric keyway, standard pinning  
**LPU reference:** White / Yellow (~level 1)  
**Composition:** holdable — merged, single row

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| pin row | 5 | 6 | standard | standard | — | 13 |

**Keyway test (§3.3.D):** **EXCLUDE — the control case.** A paracentric mouth picked with a standard hook must not qualify, or every residential lock takes a free band.

**P = 13 → W = 3.69 bits → LDS = 3**

---

### Fichet 450, 8 lever, 0 mastered

**Source:** Lever pack with false gates + fence  
**LPU reference:** Black 2 (~level 6)  
**Composition:** gated (multiplied)

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| lever pack | 8 | 5 | false gate | none | lever −1 | 2,550 |
| blocker row — fence — will not move until the levers are right | 1 | 2 | none | none | — | 4 |

**Keyway test (§3.3.D):** **EXCLUDE.** Lever family; the lever demotion already applies.

**P = 10,200 → W = 13.32 bits → LDS = 52**

---

### NATO Mersey, 14 lever

**Source:** 14 lever pack, false gates  
**LPU reference:** Black 5 (~level 7)  
**Composition:** holdable — merged, single row

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| lever pack | 14 | 5 | false gate | none | lever −1 | 163,830 |

**Keyway test (§3.3.D):** **EXCLUDE.** Lever family. No documented rest-state blocker, so no blocker row — v2.0 wrongly applied one.

**P = 163,830 → W = 17.32 bits → LDS = 72**

---

### Chubb 110 (3g110), 5 lever

**Source:** 5 lever detainer, false gates  
**LPU reference:** Red (~level 5)  
**Composition:** holdable — merged, single row

| Row | n | s | shape as found | shape used | demotions | P |
|---|---:|---:|---|---|---|---:|
| lever pack | 5 | 5 | false gate | none | lever −1 | 310 |

**Keyway test (§3.3.D):** **EXCLUDE.** Lever family.

**P = 310 → W = 8.28 bits → LDS = 26**

---

## Result

- Worksheets: **16**
- Keyway demotion applied: **3** — Kaba Penta / Penta Cross, Kaba Quattro / experT, Kaba 8
- Excluded: **13**

The rule fires on three Kaba variants and is refused on the 2-row Kaba 8
sitting immediately beside them. One sheet (Kaba Micro) is blocked on an
unknown row count and recorded as such rather than guessed.

| Lock | LDS | LPU |
|---|---:|---|
| Kwikset / Schlage 5-pin residential | 3 | White / Yellow (~level 1) |
| Kaba Micro | 11 | Green (~level 3) |
| Kaba 8, 2-row, <9 pin | 14 | Blue (~level 3–4) |
| Kaba 8, 3-row, ≥9 pin | 24 | Purple (~level 4) |
| ASSA 700 (barrel + countermilled variant) | 24 | Red (~level 5) |
| Chubb 110 (3g110), 5 lever | 26 | Red (~level 5) |
| Mul-T-Lock Jr / Classic / Interactive (Purple SKU, 5 stacks) | 28 | Purple (~level 4) |
| Abloy Classic | 38 | Brown (~level 5) |
| Kaba Penta / Penta Cross, 15–20 pin | 39 | Black 1 (~level 6) |
| Kaba Quattro / experT, 21+ pin | 47 | Black 2 (~level 7) |
| Fichet 450, 8 lever, 0 mastered | 52 | Black 2 (~level 6) |
| ASSA Twin 6000 | 55 | Black 1 (~level 6) |
| EVVA 3KS | 62 | Purple (~level 5) — scores above its LPU band |
| BiLock, 12 slider, 0 mastered | 62 | Black 2 (~level 6) |
| Abloy Protec2 | 68 | Black 3 (~level 7) |
| NATO Mersey, 14 lever | 72 | Black 5 (~level 7) |

### Known model claims, not bugs

- Kaba 8 3-row (24) ties ASSA 700 (24); LPU puts them a level apart.
- EVVA 3KS and unmastered BiLock both score 62 on identical coding.
- Kaba Quattro 47 against LPU Black 2 — the radial-dimple family still runs
  low. This is the evidence stream §3.7's trigger is waiting on.
- Penta 39 against LPU Black 1.

### Open, and not resolvable by argument

- **Mul-T-Lock interactive element: does it give feedback?** Bench observation,
  not analysis. Moves that sheet between 28 and 19. Highest-value open item.
- **Kaba Micro row count.** Teardown. Moves that sheet between 11 and 15.

