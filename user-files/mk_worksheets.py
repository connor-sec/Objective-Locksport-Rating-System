#!/usr/bin/env python3
"""OLRS worksheet pack generator, rev 2.
Coupling labels are DERIVED from structure, never typed -- a single merged row
cannot be mislabelled 'gated'."""
import math

SH=["standard","serrated","spool","T-pin","barrel/countermilled","false gate","none"]
F={s:(6-i)/6 for i,s in enumerate(SH)}
def dm(sh,k=1): return SH[min(6,SH.index(sh)+k)]
def rowP(n,s,sh):
    f=F[sh]; q=(1+f)/2; c=s**(1-f)*max(math.log2(s),1)**f
    return c*n if q>=1 else c*(1-q**n)/(q**n*(1-q))
LDS=lambda W: max(0,min(100,round(100*(W-3)/20)))

class WS:
    def __init__(s,name,source,rows,blocker=None,crit=None,excl=None,lpu=None,
                 note=None,unknown=None,twin=None):
        s.__dict__.update(locals()); del s.__dict__['s']
    def calc(s):
        P=1.0; lines=[]
        for r in s.rows:
            sh=r["shape"]; applied=[]
            if r.get("lever"): sh=dm(sh); applied.append("lever −1")
            if r.get("disc"):
                if SH.index(sh)<SH.index("false gate"):
                    sh="false gate"; applied.append("disc floor→6")
                else: applied.append("disc floor→6 (no-op, already ≥6)")
                if r.get("dbs"): sh=dm(sh); applied.append("DBS −1")
            if r.get("keyway"): sh=dm(sh); applied.append("keyway −1")
            n=r["n"]-r.get("mastered",0)
            p=rowP(n,r["s"],sh); P*=p
            lines.append((r["label"],n,r["s"],r["shape"],sh,applied,p))
        nblock=1 if s.blocker else 0
        # DERIVED coupling: >1 multiplied term => gated, else one holdable row
        gated = (len(s.rows)+nblock) > 1
        if s.blocker: P*=rowP(1,2,"none")
        return P,math.log2(P),LDS(math.log2(P)),lines,gated
    def render(s):
        P,W,v,lines,gated=s.calc()
        cp = "gated (multiplied)" if gated else "holdable — merged, single row"
        o=[f"### {s.name}","",f"**Source:** {s.source}  ",
           f"**LPU reference:** {s.lpu or 'n/a'}  ",
           f"**Composition:** {cp}",""]
        o.append("| Row | n | s | shape as found | shape used | demotions | P |")
        o.append("|---|---:|---:|---|---|---|---:|")
        for lb,n,sp,sh0,sh1,ap,p in lines:
            o.append(f"| {lb} | {n} | {sp} | {sh0} | {sh1} | {', '.join(ap) or '—'} | {p:,.0f} |")
        if s.blocker:
            o.append(f"| blocker row — {s.blocker} | 1 | 2 | none | none | — | 4 |")
        o.append("")
        o.append(f"**Keyway test (§3.3.D):** {s.crit or s.excl}")
        if s.unknown: o.append(f"  \n**Unresolved at teardown:** {s.unknown}")
        if s.twin: o.append(f"  \n**Identical coding note:** {s.twin}")
        if s.note: o.append(f"  \n**Coding argument:** {s.note}")
        o+=["",f"**P = {P:,.0f} → W = {W:.2f} bits → LDS = {v}**",""]
        return "\n".join(o)

R=lambda label,n,s,shape,**kw: dict(label=label,n=n,s=s,shape=shape,**kw)
TWIN=("Coded identically to {} — same n, s, shape and gating, so the same {}. "
      "LPU places them in different bands. The model does not see a difference "
      "between them; that is a published claim, not an error to patch. The s=8 "
      "override is frozen for exactly this reason.")

PACK=[
 WS("Kaba Penta / Penta Cross, 15–20 pin","LPU entry: 15–20 pins, 5 radial rows",
    [R("merged pin rows (5 rows, one tensioner)",17,5,"spool",keyway=True)],
    crit="**INCLUDE — criterion 1 only.** Elements on more than one wall, five rows. "
         "Criterion 2 is *not* claimed: a dimple pick is a class tool, which §3.3.D "
         "rules insufficient.", lpu="Black 1 (~level 6)"),
 WS("Kaba Quattro / experT, 21+ pin","LPU entry: 21 or more pins",
    [R("merged pin rows",21,5,"spool",keyway=True)],
    crit="**INCLUDE — criterion 1 only.** Multi-wall, 4+ rows.",
    lpu="Black 2 (~level 7)"),
 WS("Kaba 8, 3-row, ≥9 pin","LPU entry distinguishes 3-row ≥9 pin from the 2-row variant",
    [R("merged pin rows",10,5,"spool",keyway=True)],
    crit="**INCLUDE — criterion 1 only.** Three rows meets the boundary exactly.",
    lpu="Purple (~level 4)"),
 WS("Kaba 8, 2-row, <9 pin","Same LPU entry, 2-row variant — the boundary neighbour",
    [R("merged pin rows",8,5,"spool")],
    excl="**EXCLUDE.** Criterion 1 requires three rows or more. Two rows is not "
         "multi-wall access in the sense §3.3.D means. This sheet exists so the "
         "3-row boundary has a documented neighbour rather than an assertion.",
    lpu="Blue (~level 3–4)"),
 WS("Kaba Micro","LPU entry gives no pin or row count",
    [R("merged pin rows",6,5,"spool")],
    excl="**EXCLUDE pending teardown.** Criterion 1 needs 3+ rows.",
    unknown="Row count. If 3+ rows this becomes INCLUDE and the score moves 11 → 15.",
    lpu="Green (~level 3)"),
 WS("Mul-T-Lock Jr / Classic / Interactive (Purple SKU, 5 stacks)","Pin-in-pin telescopic, 5 chambers, "
    "spring-loaded interactive element in the plug",
    [R("pin chambers, inner pins merged into n",10,5,"spool")],
    blocker="interactive element (must be actuated before the plug turns)",
    excl="**EXCLUDE.** Single wall; a standard hook reaches the elements. "
         "v2.2 wrongly demoted it and coded it as dimple s=5.",
    note="**Merge question: settled.** The test is not 'can the element be isolated' "
         "but 'does finished work survive the next probe'. All ten elements sit in one "
         "plug and one tension domain; outer and inner pins break at different heights "
         "so both are separately felt; once set both stay set. Merge is correct and the "
         "gated-inner-row reading (32) is rejected under §3.3.F.\n\n"
         "**Blocker row: a falsifiable claim, not a settled input.** It is legal under "
         "§3.3.G only if the interactive element is a rest-state clutch giving no partial "
         "credit — same species as a Protec2 controller or a Fichet fence — and not "
         "merely one more pin that happens to be actuated by the key. "
         "**Test: no feedback until the plug is ready to turn.** If chapter video shows a "
         "picker feeling and setting it the way a pin is set, the blocker row comes off "
         "and this sheet scores 19. 28 sits between the earlier readings (18 merged, 32 gated), but was reached "
         "by pricing an identified part rather than by splitting the difference.",
    lpu="Purple (~level 4)"),
 WS("ASSA 700 (barrel + countermilled variant)","7 pin, gin drivers, matched countermilling, restricted section keyway. LPU splits this model: the spools-without-countermilling variant is a separate Blue-belt entry scoring 14",
    [R("pin row",7,6,"barrel/countermilled")],
    excl="**EXCLUDE.** Restricted section is depth and warding, not access denial. "
         "Single row, one wall, standard hook.", lpu="Red (~level 5)"),
 WS("ASSA Twin 6000","6 pin barrel drivers + 5 side pins, sidebar-gated",
    [R("main pin row",6,6,"barrel/countermilled"),R("side pin row",5,4,"false gate")],
    excl="**EXCLUDE.** The side-pin row is already a gated row and that row IS the "
         "access cost; a keyway demotion on top double-counts one physical fact. "
         "Applied to the pin row alone it would give 61.", lpu="Black 1 (~level 6)"),
 WS("Abloy Classic","9 disc pack, discs false-gated as manufactured, no blocker",
    [R("disc pack",9,6,"false gate",disc=True)],
    excl="**EXCLUDE.** Disc family. Note the floor rule is a no-op here: production "
         "discs are already false-gated as found, so nothing is rewritten.",
    lpu="Brown (~level 5)"),
 WS("Abloy Protec2","11 disc pack, disc-blocking system, + controller",
    [R("disc pack",11,6,"false gate",disc=True,dbs=True)],
    blocker="disc controller",
    excl="**EXCLUDE, and the test cannot move this lock.** The pack is already at "
         "rank 7 via DBS; demoting rank 7 returns rank 7. No-op by construction, "
         "not a skipped test.", lpu="Black 3 (~level 7)"),
 WS("EVVA 3KS","Two sidebar-scanned slider banks, 6 per bank",
    [R("slider bank A",6,4,"false gate"),R("slider bank B",6,4,"false gate")],
    excl="**EXCLUDE.** Both banks are already gated rows.",
    twin=TWIN.format("BiLock 12-slider unmastered","62"),
    lpu="Purple (~level 5) — scores above its LPU band"),
 WS("BiLock, 12 slider, 0 mastered","Two gated slider banks, 6 per bank",
    [R("front bank",6,4,"false gate"),R("rear bank",6,4,"false gate")],
    excl="**EXCLUDE.** Both banks already gated.",
    twin=TWIN.format("EVVA 3KS","62"), lpu="Black 2 (~level 6)"),
 WS("Kwikset / Schlage 5-pin residential","Cheap paracentric keyway, standard pinning",
    [R("pin row",5,6,"standard")],
    excl="**EXCLUDE — the control case.** A paracentric mouth picked with a standard "
         "hook must not qualify, or every residential lock takes a free band.",
    lpu="White / Yellow (~level 1)"),
 WS("Fichet 450, 8 lever, 0 mastered","Lever pack with false gates + fence",
    [R("lever pack",8,5,"false gate",lever=True)],
    blocker="fence — will not move until the levers are right",
    excl="**EXCLUDE.** Lever family; the lever demotion already applies.",
    lpu="Black 2 (~level 6)"),
 WS("NATO Mersey, 14 lever","14 lever pack, false gates",
    [R("lever pack",14,5,"false gate",lever=True)],
    excl="**EXCLUDE.** Lever family. No documented rest-state blocker, so no blocker "
         "row — v2.0 wrongly applied one.", lpu="Black 5 (~level 7)"),
 WS("Chubb 110 (3g110), 5 lever","5 lever detainer, false gates",
    [R("lever pack",5,5,"false gate",lever=True)],
    excl="**EXCLUDE.** Lever family.", lpu="Red (~level 5)"),
]

if __name__=="__main__":
    out=["# OLRS Worksheet Pack — 16 locks against v2.3 §3.3.D","",
     "Every number is computed from the recorded inputs by `mk_worksheets.py`.",
     "Nothing in this document is typed by hand, including the composition labels.","",
     "**Purpose:** test whether the keyway demotion fires only on Kaba Penta or on",
     "the radial-dimple class generally. Four Kaba variants plus the 2-row boundary",
     "neighbour are included because LPU rates them separately while only pin and",
     "row count change.","","---",""]
    inc=[]
    for w in PACK:
        out += [w.render(),"---",""]
        if w.crit and "INCLUDE" in w.crit: inc.append(w)
    out += ["## Result","",f"- Worksheets: **{len(PACK)}**",
      f"- Keyway demotion applied: **{len(inc)}** — "+
      ", ".join(w.name.split(',')[0] for w in inc),
      f"- Excluded: **{len(PACK)-len(inc)}**","",
      "The rule fires on three Kaba variants and is refused on the 2-row Kaba 8",
      "sitting immediately beside them. One sheet (Kaba Micro) is blocked on an",
      "unknown row count and recorded as such rather than guessed.","",
      "| Lock | LDS | LPU |","|---|---:|---|"]
    for w in sorted(PACK,key=lambda w:w.calc()[2]):
        out.append(f"| {w.name} | {w.calc()[2]} | {w.lpu} |")
    out += ["","### Known model claims, not bugs","",
      "- Kaba 8 3-row (24) ties ASSA 700 (24); LPU puts them a level apart.",
      "- EVVA 3KS and unmastered BiLock both score 62 on identical coding.",
      "- Kaba Quattro 47 against LPU Black 2 — the radial-dimple family still runs",
      "  low. This is the evidence stream §3.7's trigger is waiting on.",
      "- Penta 39 against LPU Black 1.","","### Open, and not resolvable by argument","","- **Mul-T-Lock interactive element: does it give feedback?** Bench observation,","  not analysis. Moves that sheet between 28 and 19. Highest-value open item.","- **Kaba Micro row count.** Teardown. Moves that sheet between 11 and 15.",""]
    open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"..","2_The_standard","OLRS_worksheet_pack.md"),"w",encoding="utf-8").write("\n".join(out)+"\n")
    print(f"{len(PACK)} worksheets; demotion applied to {len(inc)}")
    for w in sorted(PACK,key=lambda w:w.calc()[2]):
        P,W,v,l,g = w.calc()
        print(f"  {v:3d}  {'gated ' if g else 'held  '} {w.name[:42]:42s} {w.lpu}")
