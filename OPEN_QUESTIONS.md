# Open questions

These are decisions not yet made. Comment on the matching issue, or open one. Each entry gives its effect where it is known.

1. **Sprung sliders: rank or not?** **Resolved 2026-11-18.** Ranked by gate shape. A false gate is rank 6. The rule is provisional until the interactive-element bench test. BiLock and EVVA Dual rows that use it are `provisional=yes`. Previously:
   - *Beating the BiLock* (Datagram & King) says the spring-biased pins bind like pin tumblers under torque. False gates sit two depths from the true gate, and only pins 1–2 resist strongly.
   - Proposal: rank by gate shape (false gate = 6). BiLock 12 unmastered → 62, matching the existing check. EVVA Dual 0-mastered → 62.
   - Open point: does a spring that returns the slider remove feedback, or only change it (scrub instead of jiggle)? A bench test (author's BT-2 style) would settle it. See `research/sprung_sliders.md`.
2. **NATO Mersey 14: does the bolt-locking mechanism count as a blocker?** **Resolved 2026-11-18.** Yes. It is a ×4 blocker. The check moved 72 → 82. Previously:
   - Lockwiki lists "the bolt locking mechanism" as common to both variants. It also says the 14-lever lacks the *extra* mechanism of later 10-levers.
   - Today only the 10-lever gets ×4. If the 14-lever's counts too, Mersey 14 and its check go 72 → 82.
3. **Lever ties.**
   - The Yale 5-lever sashlock, Chubb 110 and other 5-lever false-gate locks all score 26. Chubb Definitive now scores 36 (detector).
   - At rank 7 a lever lock's score depends almost only on lever count, rows and blockers. Differs, tolerances, curtains and materials don't move it.
   - Is that acceptable, or is a sourced lever-quality input needed (certification class, differs)? See `research/lever_research.md`.
   - **Proposal, not applied.** Add an optional input, `cert`, only when a document names the class for that entry.
     - Source, in order: the certificate, then the maker's datasheet stating BS 3621 or an EN 12209 grade. An LPU belt is not a certificate.
     - Map, added to W after the blocker and before the LDS round: no cited class → +0; BS 3621, or EN 12209 grade 3 to 5 → **+1 bit**; EN 12209 grade 6 or 7 → **+2 bits**. One bit is 5 LDS points (`round(100 / 20)`).
     - Effect on the locks now tied at 26: a 5-lever false-gate lock with no cited class stays **26** (the Yale 5-lever sashlock, if it stays uncertified). The same geometry with BS 3621 would score **31**. Grade 6–7 would score **36**, level with today's Chubb Definitive, which already has a detector and would not also take the class bonus unless someone later decides the two stack. Names that already say "BS" (ASEC BS sash, Legge BS sash) are the ones a source could move first. This is not in the scorer.
4. **Ranges in LPU counts.** **Resolved 2026-11-18.** A bounded part count or mastered count is scored at both ends (`LDS` is the lower score, status `SCORED_RANGE`). An open-ended range stays UNSCORED. Previously:
   - Many entries give ranges ("7-8 unmastered", "≥17 pins", "2-3 mastered") or formats with different counts (Abloy Protec/Exec/Sentry 9 or 11 discs).
   - These stay UNSCORED. Options: score each bound and publish a range, or score the lower bound only.
5. **LPU as a source vs the author's framework.** **Resolved 2026-11-18.** An LPU page is allowed only when no manufacturer, patent, teardown, or wiki source states that input. Those inputs are `lpu_only=yes`, and a score that depends on one is flagged on the score row. Previously the spec allowed LPU page text and framework v2 banned it.
6. **Missing author files.** `user-files/` holds the 11 author files available to the scorer. Of the 29 files the author originally shared, 14 never arrived. A later upload included `OLRS_LDS_v2.3.md`, now at `archive/OLRS_LDS_v2.3.md`. Still not received:
   - `OLRS_section_4_v2.md`, `OLRS_worksheet_pack.md`, `OLRS_full_census.md`
   - LDS v2.3 can now be checked against current v3. Previously noted differences that the file confirms: exact sixths for `f` (the v2.3 table uses 1.000, 0.833, …, 0, despite the "even sevenths" wording; no score differences from that alone); trap provisionally at rank 6 until a stack-reset test is done; a broader keyway trigger ("more than one wall", plus a tool-required test and an exit-cut test, with exclusions). Other v2.3 vs v3 differences are noted in the archive upload.
   - Please add the remaining missing files to `user-files/`.
7. **Circular sources.** Inputs that still come only from the spec's own check examples:
   - Abloy Classic n = 9 (published sources say 5–11, commonly 9 or 11)
   - Master Lock #5 "all standard" pins
   - Kaba Penta and BiLock checks: formula checks only, no scored row depends on them

   Rows that rest only on the author's worksheet: ASSA 700 (n = 7), ABUS 55/30, American 1100, PACLOCK 90A / 90A Pro, ABUS C83. EVVA 3KS is now independently confirmed.
8. **EVVA MCS, MIWA PR, Fichet 787, IKON WSW, EVVA ICS.** Counts are partly sourced, but one input is still missing for each:
   - EVVA MCS: mastered range, and the pin row differs by generation
   - MIWA PR: no shape source
   - Fichet 787: 8 or 10 levers, and LPU says "no blocker"
   - IKON WSW: side-pin shape
   - EVVA ICS: slider count
9. **Validation.** No public data on failed attempts exists, so the LDS has not been tested against outcomes. The proposed bench study is in `research/empirical/data_collection_design.md`.
10. **Two rows: add, merge, or multiply?** Waiting for a bench test. Decision 2026-12-26, Connor: no change until the bench study.
   - Today every row is multiplied (R9). The first README said rows that can be held independently are merged by adding n. If rows are fully independent, the formula's own logic is to add their effort instead.
   - For BiLock 12 unmastered these give 62 (multiply), 47 (merge), and 29 (add effort).
   - No source says whether one row stays set while the other is picked. The manufacturer's "independent" means each row has its own sidebar.
   - The test is BT-3, in section 5 of `research/empirical/data_collection_design.md`. Its decision rule is already fixed.
