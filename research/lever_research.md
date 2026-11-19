# Lever locks: what separates hard from easy (research notes, 2026-11-10/11)

**Problem.** Every 5-lever false-gate lock scored 26 in v2. That put the Yale 5-lever sashlock (LPU Orange) level with the Chubb "Definitive" (Black 1) and above the ASSA 700 (24).
At rank 7, `c = s` and `P ≈ s · (2^n − 1)`. Positions per lever barely matter. Only the lever count, multiplied rows and a ×4 blocker (+10 LDS) move a lever lock.

## Factors and whether they can be sourced

| Factor | Sourceable for many locks? | Notes |
|---|---|---|
| Lever count | yes | already an input |
| False gates present | yes (LPU tags, teardowns) | BS 3621 requires them on locks with <9 levers, so cheap BS locks have them too: no separation |
| False gates per lever, gate tolerances | rarely / no | Mersey "1–2 per lever" (Lockwiki). Picking exploits manufacturing tolerance (Locksmith Ledger, "Lever Locks and Learning", 2022) |
| Key differs / positions | often | BS 3621 ≥1,000. Mauer Praetor B 11 levers, ~60 million (dormakaba). WE 30C 6 depths, 1,679,616 (Matt Blaze). MIWA 4 steps. Moves LDS by only ~1–2 |
| Detector / lever-freeze / bolt block | yes, for named high-security locks (patents, teardowns) | Chubb Detector (Daniel Lucian Library; Fincher, *Chubb locks from 1818*). WE 30C serrated "tumbler lock" (Blaze). Later Mersey 10-lever bolt block (Lockwiki). Fichet 787 blocking piece (Lockwiki). **Adopted in v3 as blocker ×4** |
| Separate stacks with own sidebar | yes (teardowns) | Fichet 450 2×5 (adopted v3). Mersey has two stacks but one stump, so it is merged |
| Certification class (EN 1300 A–D, VdS, BS 3621, EN 12209) | yes, reliably | outcome-based rating, not a part count; possible evidence tier |
| Curtain | common on cheap and high-security locks alike | does not separate |
| Lever material | published | no link to feedback |

## Locks compared (score after v3)

| Lock | Inputs | LDS |
|---|---|---|
| Yale 5-lever sashlock | 5 lever FG; non-BS 3621 (Yale PM550) | 26 |
| Chubb "Definitive" | 5 lever FG + detector | 36 |
| Fichet 450 (0 mastered) | 2 × 5 wafer FG | 57 |
| NATO Mersey 14 / 10 | 14 lever FG / 10 lever FG + bolt block | 72 / 62 |
| Tann 10-lever | 10 lever FG (LPU) | 52 |
| MIWA U9 (9) | 9 rotary tumblers, s = 4, FG (rank 6) | 35 |
| Mauer Praetor B 70079 | 11 levers per dormakaba (LPU: 10 + control lever); no false-gate source | UNSCORED (52 if FG sourced; 62 if control lever = blocker) |
| Western Electric 30C | 8 lever FG + lever-freeze | 52 |

## Sources
- BS 3621 summaries: blackwater-locks FAQ; Duffells; Architects' Journal (3-lever ≤ ~100 differs)
- EN 1300 classes A–D (eurosafe, BSVTA); EN 12209 grades
- Chubb Detector: https://daniellucian.com/library/chubb-detector-lock/ ; https://historyinportsmouth.co.uk/people/Chubb%20Locks%20from%201818.pdf ; antique-locks.com thread "A brief history of the Chubb detector lock"
- Western Electric 30B/30C: https://www.mattblaze.org/photos/misc/wecolock/
- NATO Mersey: https://web.archive.org/web/2024/https://www.lockwiki.com/index.php/NATO_Mersey
- Fichet 480/450/484: https://web.archive.org/web/2024/https://www.lockwiki.com/index.php/Fichet_480 ; http://protectvol.online.fr/484.html
- MIWA catalogue U9 / PR: https://online.flipbuilder.com/bnqk/lhtg/files/basic-html/page69.html , page70.html
- Mauer Praetor B: dormakaba product page (11 levers, ~60 million variations, EN 1300 B, VdS 2)
- Locksmith Ledger, "Lever Locks and Learning" (2022)
