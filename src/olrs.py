#!/usr/bin/env python3
"""OLRS - Objective Locksport Rating System: Lock Difficulty Score (LDS), v3.

One file: formula, reference checks, LPU-tag reader, per-lock sourced overrides (v1 -> v2 -> v3), CSV writer.

Usage (from the repo root):
    python3 src/olrs.py --check                 # reference checks only
    python3 src/olrs.py --verify                # rebuild scores from data/inputs.csv and diff; does not write
    python3 src/olrs.py                         # rescore -> data/olrs_scores.csv, data/olrs_scores_other_belts.csv
    python3 src/olrs.py --data PATH --out DIR   # other LPU snapshot / output folder
Needs Python 3.8+, standard library only.
Input: data/lpu_snapshot.json = trimmed copy of LPU belt-explorer data.json (see data/README.md).
"""
import json, re, csv, math, collections, argparse, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.dirname(HERE)

# ---------------- formula ----------------
F={1:1.0,2:0.833,3:0.667,4:0.5,5:0.333,6:0.167,7:0.0}
POS={'pin':6,'dimple':5,'lever':5,'disc':6,'slider':4,'wafer':5,'pump':4,'magnetic':2,
   'rotary':4}  # rotary: MIWA rotary tumblers, s=4 = manufacturer step count (MIWA catalogue p69/p70)
def prow_f(n, s, f):
    """Row probability from a position count s and a feedback value f. f may be a weighted average."""
    q=(1+f)/2
    c=s**(1-f)*(math.log2(s)**f)
    if f==1: return c*n
    return c*(1-q**n)/(q**n*(1-q))
def prow(n,kind,rank):
    return prow_f(n, POS[kind], F[min(rank,7)])
def mix_f(parts):
    """parts are (n, rank). f_eff is the count-weighted average of each pin's f. Returns (n, f_eff)."""
    active=sum(n for n,_ in parts)
    fe=sum(n*F[min(rank,7)] for n,rank in parts)/active
    return active, fe
def lds(rows,blocker=False):
    P=1
    for r in rows: P*=prow(*r)
    if blocker: P*=4
    W=math.log2(P)
    return W, max(0,min(100,round(100*(W-3)/20)))


# ---------------- reference checks ----------------
# (name, rows, blocker, expected).  v3 values; v1 values in REFS_V1 for the record.
REFS=[('Master Lock #5',[(4,'pin',1)],0,2),('Abloy Classic',[(9,'disc',6)],0,38),
 ('Kaba Penta',[(17,'dimple',4)],0,39),('Fichet 450',[(5,'wafer',6),(5,'wafer',6)],0,57),
 ('6 pin r5 x 5 slider r2',[(6,'pin',5),(5,'slider',2)],0,40),('BiLock 12 unmastered',[(6,'slider',6),(6,'slider',6)],0,62),
 ('Abloy Protec2',[(11,'disc',7)],1,68),('NATO Mersey 14',[(14,'lever',7)],1,82)]
REFS_V1=[('Fichet 450',[(8,'lever',7)],1,52),('ASSA Twin 6000',[(6,'pin',5),(5,'slider',6)],0,55)]
def check_refs(verbose=True):
    ok=True
    for tag,R in (('v3',REFS),('v1 (superseded inputs, formula check only)',REFS_V1)):
        if verbose: print('Reference checks',tag)
        for nm,r,b,exp in R:
            W,l=lds(r,b); good=(l==exp); ok&=good
            if verbose: print(f'  {nm:24s} bits={W:6.3f} LDS={l:3d} expected={exp:3d} {"OK" if good else "FAIL"}')
        if verbose and tag=='v3':
            print('  note: NATO Mersey 14 expected changed in 3.1.0 from 72 to 82 (bolt-lock blocker)')
    return ok

# ---------------- LPU tag reader (generic scoring) ----------------
LPU = 'https://lpubelts.com/locks/{}.html'

KIND = {'Pin-tumbler':'pin','Dimple':'dimple','Lever':'lever','Lever/sidebar':'lever',
        'Disc detainer':'disc','Slider':'slider','Sidepins':'slider','Wafer':'wafer',
        'Pump/push':'pump','Magnet':'magnetic'}
UNRANKED = ['torpedo','shark fin','magic dom','interlocking','tree driver','tree pin','trees','tapered',
            'trampoline','bottlenose','forked','graduated spool','rotating gated','rotating finger',
            'finger pin','fingerpin','opposing overset','pyramid','trap element','trap pin',
            'butterfly','profile disc','recessed','anti-bump pin','as pins','pfaffenhain','dom torpedos','active element']
def name(x): return ' / '.join((m.get('make','')+' '+m.get('model','')).strip() for m in x['makeModels'])
def line(x):
    m = x['makeModels'][0]; return (m.get('make','')+' '+m.get('model','')).strip()

# One pin shape, with an optional noun: "spools", "gin spool drivers", "all standard pins".
_SHAPE = (r"(?:all\s+standard|standard|regular|serrated|spool(?:ed|s)?|mushrooms?|t[- ](?:pins?|spools?)|gins?|barrels?|false\s+gates?)\b"
          r"(?:[- ]spools?\b)?(?:\s+(?:key\s?pins?|driver\s?pins?|pins?|drivers?)\b)?")
# "no spools", "does not have false gates", "no spools, mushrooms or serrated pins". A comma alone ends the negation.
_NEGATED = re.compile(r"\b(?:no|not|without|(?:does\s+not|doesn't|do\s+not|don't)\s+have)\s+(?:any\s+|a\s+)?"
                      + _SHAPE + r"(?:(?:\s*,\s*" + _SHAPE + r")*\s*,?\s+n?or\s+" + _SHAPE + r")?")
_GIN = r'\b(?:gins?|barrels?)\b'
# "standard" counts as a pin shape only next to a pin noun, or in a list with another shape. Not "standard profile".
_STD_END = r'(?=\s*(?:$|[,;.)&+/]|and\b|or\b))'
_SEP = r'\s*(?:,|&|\+|/|\band\b|\bor\b)\s*(?:\d+\s+)?'
_STD = re.compile(r'\ball\s+standard\b|\b(?:standard|regular)\s+(?:key\s?pins?|driver\s?pins?|pins?|drivers?)\b'
                  r'|\b\d+\s+(?:standard|regular)\b' + _STD_END
                  + r'|\b(?:standard|regular)' + _SEP + r'(?:serrated|spool|mushroom|t[- ](?:pin|spool)|gin\b|barrel)'
                  + r'|\b(?:spool(?:ed|s)?|mushrooms?|serrated|gins?|barrels?|pins?|drivers?)' + _SEP + r'(?:standard|regular)\b' + _STD_END)
# A compound such as "gin spool" or "serrated spool" is one shape. Each match is removed before the next pattern is tried.
_PIN_RANKS = ((5, _GIN + r'(?:[- ](?:bottles?|spools?)\b)*'), (4, r'\b(?:spooled\s+)?t[- ](?:pins?|spools?)\b'),
              (3, r'(?:\bserrated[- ])?spool|mushroom'), (2, r'\bserrated\b(?!/threaded\s+milling)'))
def pin_ranks(t):
    """Every rank-table pin rank stated in lowercase text t. More than one is a mixed row (R29)."""
    ranks = {1} if _STD.search(t) else set()
    for rank, pat in _PIN_RANKS:
        t, k = re.subn(pat, ' ', t)
        if k: ranks.add(rank)
    return ranks

def shape_rank(kind, text, feats):
    t = _NEGATED.sub(' ', text.lower().replace('’', "'"))
    plain = t.replace('-', ' ')  # "shark-fin" and "shark fin" are the same shape
    hits = [u for u in UNRANKED if re.search(r'\b'+re.escape(u.replace('-', ' ')), plain)  # \b: not "interactive element"
            and not re.search(r'(no|without|not)\s+'+re.escape(u.replace('-', ' ')), plain)]
    if 'sprung sliders' in t and kind=='slider' and 'unsprung sliders' in t and t.count('sprung sliders')==t.count('unsprung sliders'):
        hits=[h for h in hits if h!='sprung slider']
    if hits: return None, 'shape not in rank table: '+', '.join(sorted(set(hits)))
    if kind=='magnetic': return 7, 'magnetic (always rank 7)'
    fg = ('false gates' in t) and not re.search(r'(no|without|few or no)\s+false gates', t)
    if kind in ('slider','lever','disc','wafer','pump'):
        if fg: return 6,'false gates'
        if kind=='disc': return 6,'disc detainer floor (rank 6)'
        return None,'shape of '+kind+' row not stated'
    r=None; why=[]
    milled = re.search(r'countermill|undercut milling|serrated/threaded milling|matched sleeve|matching sleeve|matched milling|matching countermilling', t)
    mushroom = 'mushroom' in t
    stated_std = re.search(r'all standard|standard pins|\d+ standard pins|standard drivers|regular pins', t)
    serr = re.search(r'serrated(?!/threaded milling)', t.replace('serrated/threaded milling',''))
    # R28: mushroom is rank 3, the same rank as spool. Mushroom with a different rank stays mixed.
    mixed = len(pin_ranks(t)) > 1
    if mushroom and mixed:
        return None, 'mixed pin row (R29). Mushroom pins are stated with another pin rank, and the count of each type is not stated.'
    if re.search(_GIN, t):
        if milled and not re.search(r'no countermilling|no milling', t): r=5; why.append('barrel/gin + countermilling')
        else: return None,'barrel/gin without countermilling (not in rank table)'
    elif re.search(r'\bt[- ](?:pin|spool)', t): r=4; why.append('T-pin/T-spool')
    elif 'spool' in t and mushroom: r=3; why.append('spool/mushroom')
    elif 'spool' in t: r=3; why.append('spool')
    elif mushroom: r=3; why.append('mushroom')
    elif serr: r=2; why.append('serrated')
    elif stated_std: r=1; why.append('all standard (stated)')
    if mixed:
        return None, 'mixed pin row (R29). Pins of more than one rank are stated. A sourced count for each type is needed.'
    if r is None: return None,'pin/dimple shape not stated (LPU does not tag standard pins)'
    return r, '+'.join(why)

RANGE = re.compile(r'[<>≥≤]|\bor more\b|\bor fewer\b|\bup to\b|\d+\s*-\s*\d+|\d+\+|\busually\b', re.I)
def parse_n(v):
    """single exact count for the main row"""
    m = re.findall(r'(\d+)\s*-?\s*(pins?|pin stacks|stacks|levers?|sliders?|discs?|wafers?|unmastered (?:elements|levers))\b', v, re.I)
    return m

def generic(x):
    v = x.get('version','') or ''; feats=[f for f in x.get('features',[]) if f not in ('Flickr Update','Latest Changelog','Under Review ⚑')]
    mech = x.get('lockingMechanisms',[]); notes = x.get('notes','') or ''
    text = ' '.join([v]+feats+[notes])
    out = dict(rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', status='UNSCORED', missing='', src=LPU.format(x['id']))
    kinds=[KIND.get(m) for m in mech]
    if not mech: out['missing']='locking mechanism not listed'; return out
    if None in kinds: out['missing']='mechanism has no position count in table: '+', '.join(m for m in mech if m not in KIND); return out
    kinds=list(dict.fromkeys(kinds))
    blocker = any(k in feats for k in ('Disc controller','Interactive element'))
    out['blocker']='y' if blocker else 'n'
    if len(kinds)>1:
        out['missing']='per-row part counts / row relationship for multi-mechanism lock ('+'+'.join(mech)+')'; return out
    kind=kinds[0]
    if 'Pin-in-pin' in feats or 'pin-in-pin' in v.lower(): out['missing']='pin-in-pin inner/outer counts'; return out
    # mastering
    vm = re.search(r'(\S+)\s*(?:\(zero\)\s*)?mastered', v, re.I)
    if 'unmastered' in v.lower(): mastered=0; mtxt='n given as unmastered'
    elif re.search(r'\bno mastered', v, re.I): mastered=0; mtxt='0'
    elif vm:
        tok=vm.group(1)
        if re.fullmatch(r'\d+', tok): mastered=int(tok); mtxt=tok
        elif tok=='0' or 'zero' in v.lower(): mastered=0; mtxt='0'
        else: out['missing']='mastered count is a range ('+v+')'; return out
    elif re.search(r'master|VPI', v, re.I): out['missing']='mastered count'; return out
    else: mastered=0; mtxt='0 (none stated)'
    if RANGE.search(v) and not re.search(r'\d+\s*-\s*\d+\s*mastered', v):
        out['missing']='n (LPU gives a range: '+v+')'; return out
    ns = parse_n(v)
    if not ns: out['missing']='n (part count not stated)'; return out
    nums = set(int(a) for a,_ in ns)
    if len(nums)!=1: out['missing']='n ambiguous ('+v+')'; return out
    n_raw = nums.pop()
    rank, why = shape_rank(kind, text, feats)
    if rank is None: out['missing']=why; return out
    adj=[]
    if kind=='lever': rank+=1; adj.append('lever +1')
    if kind=='disc' and rank<6: rank=6
    if 'Disc blocker system' in feats: rank+=1; adj.append('disc-blocking +1')
    if kind=='dimple':
        rm = re.search(r'(\d+)\s*(?:\+\s*)?(rows?|directions)', v)
        if not rm: out['missing']='dimple row count (needed for keyway rule)'; return out
        if int(rm.group(1))>=3: rank+=1; adj.append('restricted keyway, >=3 rows +1')
    rank=min(rank,7)
    n=max(1,n_raw-mastered)
    out.update(rows=f'{n} {kind} {why}', mastered=mtxt, adjustments='; '.join(adj) or 'none', _rows=[(n,kind,rank)], _blk=blocker)
    return finish(out)

def finish(out):
    P=1
    for r in out['_rows']: P*=prow(*r)
    if out['_blk']: P*=4
    W=math.log2(P); ldsv=max(0,min(100,round(100*(W-3)/20)))
    out['bits']=f'{W:.2f}'; out['LDS']=ldsv; out['LDS_low']=ldsv; out['LDS_high']=ldsv
    out['status']='SCORED'; out['missing']=''
    out.setdefault('lpu_only','yes'); out.setdefault('provisional','no')
    out.setdefault('_bounds',[tuple(out['_rows'])])
    return out

def lds_of(rows, blk):
    P=1
    for r in rows: P*=prow(*r)
    if blk: P*=4
    return max(0,min(100,round(100*(math.log2(P)-3)/20)))

# ---------------- sourced overrides: v1 (web-sourced) ----------------
REF='OLRS task spec reference inputs (user-supplied)'
TOOOL2='https://toool.nl/images/f/f3/Abloypart2.pdf'
def S(rows, rowtxt, mastered, adj, blk, src, note=''):
    o=dict(rows=rowtxt, mastered=mastered, adjustments=adj, blocker='y' if blk else 'n', bits='', LDS='', status='', missing=note, src=src, _rows=rows, _blk=blk)
    o=finish(o); o['missing']=note; return o
def SM(parts, rowtxt, mastered, adj, blk, src, note='', mastered_n=0):
    """One row whose pins do not all share a rank. parts are (n, kind, rank). R29."""
    kind=parts[0][1]
    s=POS[kind]
    active, fe = mix_f([(n, rank) for n,_,rank in parts])
    n=max(1, active-mastered_n)
    P=prow_f(n, s, fe)
    if blk: P*=4
    W=math.log2(P)
    ldsv=max(0,min(100,round(100*(W-3)/20)))
    return dict(rows=f'{rowtxt}, f_eff={fe:.4f}', mastered=mastered, adjustments=adj or 'none', blocker='y' if blk else 'n',
        bits=f'{W:.2f}', LDS=ldsv, LDS_low=ldsv, LDS_high=ldsv, status='SCORED', missing=note, src=src,
        lpu_only='yes', provisional='no', _rows=parts, _blk=blk, _mixed=True, _feff=fe)
def U(missing, src_extra='', rows='', blk='n'):
    return dict(rows=rows, mastered='', adjustments='', blocker=blk, bits='', LDS='', LDS_low='', LDS_high='', status='UNSCORED', missing=missing, src=src_extra, lpu_only='no', provisional='no')
def from_bounds(bound_rows, rowtxt, mastered, adj, blk, src, note='', provisional='no'):
    """Score each bound. LDS is the lower score. Status is SCORED_RANGE when the bounds differ."""
    scored=[S(rows, rowtxt, mastered, adj, blk, src, note) for rows in bound_rows]
    lo=min(scored, key=lambda o: o['LDS']); hi=max(scored, key=lambda o: o['LDS'])
    lo['LDS_low']=lo['LDS']; lo['LDS_high']=hi['LDS']
    if lo['LDS']!=hi['LDS']: lo['status']='SCORED_RANGE'
    lo['_bounds']=bound_rows
    lo['provisional']=provisional
    return lo
def apply_mastered(rows, mastered):
    """Remove mastered parts from the first rows. Each row stays at least 1. Same rule as Fichet's one-row subtraction."""
    out=[list(r) for r in rows]; m=int(mastered)
    for i in range(len(out)):
        take=min(out[i][0]-1, m); out[i][0]-=take; m-=take
    if m: return None
    return [tuple(r) for r in out]
OV = {
 'e87f0ca2': lambda L: S([(11,'disc',7)],'11 disc false gate','0 (none stated)','disc floor 6; disc-blocking +1 -> 7',True,
     L+' (False gates, Disc controller, Disc blocker system); n=11: https://www.assaabloy.com/nz/en/solutions/products/keying-systems-and-cylinders/keying-platforms/abloy-protec2 ("Symmetrical 11 Disc"); '+REF),
 '735439dd': lambda L: from_bounds([[(9,'disc',7)],[(11,'disc',7)]],'9 or 11 disc false gate','0 (none stated)','disc floor 6; disc-blocking +1 -> 7',True,
     L+'; https://www.assaabloy.com/nz/en/solutions/products/keying-systems-and-cylinders/keying-platforms/abloy-protec ("9 or 11 Disc")', 'bounded disc count, both ends scored'),
 '1a7a23d4': lambda L: S([(11,'disc',6)],'11 disc false gate','0 (none stated)','disc floor 6',True,
     L+' (False gates, Disc controller); n=11 (9 code + 2 zero discs) for Disklock Pro: '+TOOOL2),
 '87eaa964': lambda L: S([(11,'disc',6)],'11 disc false gate','0 (none stated)','disc floor 6',False, L+' (False gates); n=11: '+TOOOL2),
 'fc627b17': lambda L: from_bounds([[(9,'disc',6)],[(11,'disc',6)]],'9 or 11 disc false gate','0 (none stated)','disc floor 6',False,
     L+'; '+TOOOL2+'; https://www.lockwiki.com/index.php/Abloy_Exec', 'bounded disc count, both ends scored'),
 '2ae6a691': lambda L: from_bounds([[(9,'disc',6)],[(11,'disc',6)]],'9 or 11 disc false gate','0 (none stated)','disc floor 6',False,
     L+'; https://eurogrupsa.com.ua/wp-content/uploads/2021/06/ABLOY-keys-2019.pdf', 'bounded disc count 9 or 11, both ends scored'),
 'cad3eff0': lambda L: U('n: only code-disc count published (9); total incl. rear zero discs (1 or 2) not stated', L+'; https://blackbag.toool.nl/wp-content/uploads/2023/10/lockcon2023_idanhurja_talk_handout_version.pdf'),
 '12ff8c25': lambda L: U('n: only code-disc count published (10); total incl. rear zero discs not stated', L+'; https://blackbag.toool.nl/wp-content/uploads/2023/10/lockcon2023_idanhurja_talk_handout_version.pdf'),
 '57fbcb1b': lambda L: S([(10,'disc',6)],'10 disc false gate','0 (none stated)','disc floor 6',False,
     L+' (False gates); n=10 "Number of Active Locking Elements": https://www.dom-security.com/es/en/products/dom-diamant', 'DOM also markets "21 rotating discs" (incl. non-locking discs); active-element figure used'),
 '3198fffc': lambda L: U('n: sources conflict (8, 9, or 10 discs); also Profile discs not in rank table', L+'; https://www.tokoz.cz/content/wys_pages/TOKOZ_-_Catalogue_2021_3in1.pdf; SKG cert 654.393.01'),
 'e92d29ad': lambda L: U('shape not in rank table: profile discs (n=14 per TOOOL)', L+'; https://toool.nl/images/7/72/Abloypart4.pdf'),
 '55053299': lambda L: S([(6,'pin',5),(5,'slider',6)],'6 pin barrel x 5 slider false gate','0 (none stated)','none',False,
     L+' (6 barrel drivers, serrated milling, 5 side pins, active sidebar); sidepin false gates: '+REF+' (ASSA Twin 6000)'),
 '104776ef': lambda L: S([(6,'pin',5),(5,'slider',6)],'6 pin gin+undercut milling x 5 slider false gate','0 (none stated)','none',False,
     L+' (gin drivers, undercut milling, 6 stacks, 5 side pins); sidepin false gates: '+REF+' (ASSA Twin 6000)'),
 '340154fa': lambda L: S([(8,'lever',7)],'8 lever false gate','0','lever +1 -> 7',True,
     L+' (False gates, 0 mastered); n=8 and blocker: '+REF, 'reference n=8 mapped to the 0-mastered variant; LPU gives no lever count'),
 '4abcb403': lambda L: S([(7,'lever',7)],'7 lever false gate (8 - 1 mastered)','1','lever +1 -> 7',True,
     L+' (False gates, 1 mastered lever); total 8 levers and blocker: '+REF, 'derived from reference total of 8 levers'),
 'f29a212f': lambda L: S([(14,'lever',7)],'14 lever false gate','0 (none stated)','lever +1 -> 7',False, L+' (14 lever); false gates: '+REF),
 '4f2ed774': lambda L: S([(10,'lever',7)],'10 lever false gate','0 (none stated)','lever +1 -> 7',False, L+' (10 lever); false gates: '+REF+' (NATO Mersey)'),
 '71c7270b': lambda L: S([(8,'lever',7)],'8 lever false gate','n given as unmastered','lever +1 -> 7; sidebar not a separate parts row',False, L+' (8 unmastered elements, barred False gates, Active sidebar)'),
 'd1272b9f': lambda L: S([(9,'lever',7)],'9 lever false gate','n given as unmastered','lever +1 -> 7; sidebar not a separate parts row',False, L+' (9 unmastered elements, barred False gates, Active sidebar)'),
 '72215ba4': lambda L: S([(5,'lever',7)],'5 lever false gate','0 (none stated)','lever +1 -> 7',False, L+' (5 lever, False gates)'),
 'ab1cdc56': lambda L: S([(5,'lever',7)],'5 lever false gate','0 (none stated)','lever +1 -> 7',False, L+' (5 lever, False gates; curtain not a formula input)'),
 '5e090448': lambda L: S([(7,'lever',7)],'7 lever false gate','0 (none stated)','lever +1 -> 7',False, L+' (7 lever, False gates, sliding levers)'),
 'b5df156e': lambda L: S([(10,'lever',7)],'10 lever false gate','0 (none stated)','lever +1 -> 7',False, L+' (10 lever, False gates)'),
 '281aa393': lambda L: U('blocker status: LPU lists "Additional control lever"; not established whether it gives no feedback (blocker)', L),
 '75fb1e5c': lambda L: S([(6,'pin',5),(4,'slider',6)],'6 pin barrel x 4 slider false gate','0 (none stated)','none',False, L+' (6 pin 4 slider, barrel drivers, serrated milling, false gates, active sidebar)'),
 '29ab2852': lambda L: S([(6,'pin',5)],'6 pin gin + countermilling','0 (none stated)','none',False,
     'https://www.youtube.com/watch?v=7z5tRQhs0Rw (gut: six chambers, gin-bottle drivers, matched countermilling, no sidebar); https://fairwaysupply.com/wp-content/uploads/2026/02/ASSA-Inc.-_2026.pdf (600 series: no sidebar or side pins)'),
 'ab1e901f': lambda L: U(f'shape not in rank table: sprung sliders (rule example). Note: the spec reference "BiLock 12 unmastered = 62" scores this exact lock; adopt it if the reference overrides the rule', L+'; '+REF),
}
OV['c800618f']=lambda L: S([(4,'pin',1)],'4 pin standard','0 (none stated)','none',False, L+'; n=4 and all-standard: '+REF)
OV['da09d849']=lambda L: from_bounds([[(5,'disc',6)],[(11,'disc',6)]],'5 to 11 disc false gate','0 (none stated)','disc floor 6',False,
    L+' (False gates); n: https://www.assaabloy.com/nz/en/solutions/products/keying-systems-and-cylinders/keying-platforms/abloy-classic ("Asymmetrical 5 to 11 Disc"); https://www.lockwiki.com/index.php/Abloy_Classic ("5 to 11")',
    'formula check n=9 is not used; manufacturer gives a bounded range')
NOTES = {'68b5a797':'(spec reference Kaba Penta n=17 -> 39 lies in this range but cannot fix n)'}
# ---------------- build / write ----------------
_OPEN_COUNT=re.compile(r'[<>≥≤]|\bor more\b|\bor fewer\b|\bup to\b|\d+\+|\busually\b', re.I)
_BOUND_N=re.compile(r'(\d+)\s*(?:-|–|to|or)\s*(\d+)\s*(pins?|pin stacks|stacks|levers?|sliders?|discs?|wafers?)', re.I)
_BOUND_M=re.compile(r'(\d+)\s*(?:-|–|to)\s*(\d+)\s*mastered', re.I)
NOT_LPU_ONLY={'c800618f','c7d2eca1','2ae1e0b8','8ad36e8a','fb5a9eb7','85d93eb1','ef4e0295','f7452b9f',
 '5a4310d5',  # 30C: n, false gate, and lever-freeze are all in the Blaze teardown
 'a2bd7f1e','ccdbffbf',  # MIWA LB and WR: count and false-gate groove are in the MIWA catalogues
 '29ab2852','814c5368',  # ASSA 600 gut; MIWA LS7 catalogue
 '1459e2c6','594b1a1c',  # Desmo 8: Lockwiki; Gerda HSS: picker write-up
 '74c225d1',  # PL410 identified as PL410-PRO; same 7 spool source as 90A-PRO
 '039a239f',  # Desmo 6: overview PDF
 'c942490e',  # Master 410: Lockwiki body states 5 spools and 1 serrated pin
 '366d5f50',  # Master 6835: manufacturer table and spool sentence
 '5a91e6a5','38289b36','562e964e','dff62f52','f10deed6','79adf554','4bbeeb48'}  # White Masters: own page count, LockEpedia shape by Connor's decision
PROVISIONAL_IDS={'533c7408','1e197456','ccdbffbf'}  # WR tumblers are sprung (catalogue: tumbler springs)
def _sprung(x):
    t=(' '.join([x.get('version') or '']+list(x.get('features') or [])+[x.get('notes') or ''])).lower().replace('unsprung slider','')
    return 'sprung slider' in t
def try_range(x):
    """Score both ends of one bounded n or mastered range. Open-ended counts stay unscored. None means leave the row unscored."""
    v=x.get('version') or ''
    if not v: return None
    nm=_BOUND_N.search(v); mm=_BOUND_M.search(v)
    if not nm and not mm: return None
    if _OPEN_COUNT.search(v): return None  # R20: open-ended, even when a bounded range is also in the text
    feats=[f for f in (x.get('features') or []) if f not in ('Flickr Update','Latest Changelog','Under Review ⚑')]
    mech=x.get('lockingMechanisms') or []
    kinds=[KIND.get(m) for m in mech]
    if not mech or None in kinds or len(dict.fromkeys(kinds))!=1: return None
    if 'Pin-in-pin' in feats or 'pin-in-pin' in v.lower(): return None
    kind=list(dict.fromkeys(kinds))[0]
    text=' '.join([v]+feats+[x.get('notes') or ''])
    rank, why = shape_rank(kind, text, feats)
    if rank is None: return None
    adj=[]
    if kind=='lever': rank+=1; adj.append('lever +1')
    if kind=='disc' and rank<6: rank=6
    if 'Disc blocker system' in feats: rank+=1; adj.append('disc-blocking +1')
    if kind=='dimple':
        rm=re.search(r'(\d+)\s*(?:\+\s*)?(rows?|directions)', v)
        if not rm: return None
        if int(rm.group(1))>=3: rank+=1; adj.append('restricted keyway, >=3 rows +1')
    rank=min(rank,7)
    blocker=any(k in feats for k in ('Disc controller','Interactive element'))
    if nm:
        n_bounds=(int(nm.group(1)), int(nm.group(2)))
    else:
        nums=set(int(a) for a,_ in parse_n(v))
        if mm: nums-={int(mm.group(1)), int(mm.group(2))}
        if len(nums)!=1: return None
        n0=nums.pop(); n_bounds=(n0, n0)
    m_bounds=(int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)
    nets=[]
    for n in n_bounds:
        for m in m_bounds:
            nets.append(max(1, n-m))
    bounds=[[(n, kind, rank)] for n in sorted(set(nets))]
    nlo, nhi = n_bounds
    mlo, mhi = m_bounds
    rowtxt=(f'{nlo} to {nhi} {kind}' if nlo!=nhi else f'{nlo} {kind}')+f' {why}'
    if mlo!=mhi: rowtxt += f', mastered {mlo} to {mhi}'
    mtxt=f'{mlo}-{mhi}' if mlo!=mhi else ('0 (none stated)' if mlo==0 else str(mlo))
    return from_bounds(bounds, rowtxt, mtxt, '; '.join(adj) or 'none', blocker, LPU.format(x['id']), 'bounded range, both ends scored')
def build(entries):
    out=[]
    for x in entries:
        L=LPU.format(x['id'])
        o = OV[x['id']](L) if x['id'] in OV else generic(x)
        if o['status']=='UNSCORED' and x['id'] not in OV:
            ranged=try_range(x)
            if ranged: o=ranged
        if x['id'] in NOTES: o['missing']=(o['missing']+' '+NOTES[x['id']]).strip()
        if not o['src']: o['src']=L
        if str(o['status']).startswith('SCORED'):
            o['lpu_only']='no' if x['id'] in NOT_LPU_ONLY else 'yes'
            o['provisional']='yes' if (_sprung(x) or x['id'] in PROVISIONAL_IDS) else 'no'
        else:
            o['lpu_only']='no'; o['provisional']='no'
            o.setdefault('LDS_low',''); o.setdefault('LDS_high','')
        out.append(dict(lpu_id=x['id'], belt=x['belt'], lock=name(x)+(f" ({x['version']})" if x.get('version') else ''),
           rows=o['rows'], mastered=o['mastered'], adjustments=o['adjustments'], blocker=o['blocker'], bits=o['bits'],
           LDS=o['LDS'], LDS_low=o.get('LDS_low',''), LDS_high=o.get('LDS_high',''), status=o['status'],
           missing_input=o['missing'], sources=o['src'], lpu_only=o['lpu_only'], provisional=o['provisional'],
           _line=line(x), _bounds=o.get('_bounds'), _rows=o.get('_rows'), _blk=o.get('_blk'),
           _mixed=o.get('_mixed', False)))
    return out
COLS=['lpu_id','belt','lock','rows','mastered','adjustments','blocker','bits','LDS','LDS_low','LDS_high','status','missing_input','sources','lpu_only','provisional']
def write(fn, rows):
    with open(fn,'w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,COLS,extrasaction='ignore'); w.writeheader(); w.writerows(rows)
# 8-pin BiLock. The manufacturer states two rows and two sidebars. 4 per row is derived, not quoted: 6 per side less 2.
BILOCK8_SRC='https://www.australianlock.com.au/ts1643001722/attachments/Page/39/BiLock%20Ultimate%20Master%20Keying%20Systems%20-%20BR7.pdf; https://securitysnobs.com/BiLock-Brand-Info.html'
BILOCK8_NOTE='PROVISIONAL. Manufacturer: the 8 and 12 pin designs have two sidebars and false gates, and each row of pins has its own sidebar. 4 per row is derived: the dealer says the short key lacks 2 cuts on each side, and the 12 pin has 6 per side. Mastered count is the LPU version.'
# ---------------- sourced overrides: v2 (inputs from the author's own OLRS files, 2026-11-10) ----------------
WSF='user file mk_worksheets.py (OLRS worksheet pack rev 2)'
CAT='user file lds_v22.py (LDS v2.2 reference CATALOGUE)'
def U2(x): return LPU.format(x)
V2 = {
 'f7452b9f': lambda L: S([(6,'slider',6),(6,'slider',6)],'6 slider false gate x 6 slider false gate','0','none',False,
     L+' (Unsprung sliders, False gates, Active sidebar, no mastered sliders); 2 banks x 6 sliders, false gate: '+WSF+' "EVVA 3KS: Two sidebar-scanned slider banks, 6 per bank"',
     'user worksheet labels 3KS LPU Purple; current LPU has the false-gate/0-mastered variant at Black 1'),
 'ef4e0295': lambda L: S([(7,'pin',5)],'7 pin gin + countermilling','0 (none stated)','none',False,
     L+' (gin drivers, matched sleeve); n=7: '+WSF+' "ASSA 700 (barrel + countermilled variant): 7 pin, gin drivers, matched countermilling ... LPU Red"'),
 '340154fa': lambda L: S([(8,'lever',7)],'8 lever false gate','0','lever +1 -> 7',True,
     L+' (False gates, 0 mastered); n=8 + fence blocker: '+REF+'; confirmed by '+WSF+' "Fichet 450, 8 lever, 0 mastered: Lever pack with false gates + fence"'),
 '4abcb403': lambda L: S([(7,'lever',7)],'7 lever false gate (8 - 1 mastered)','1','lever +1 -> 7',True,
     L+' (False gates, 1 mastered lever); 8-lever pack + fence: '+WSF, 'n derived: 8 levers (user worksheet) minus 1 mastered (LPU)'),
}
V2_OTHER = {
 'c7d2eca1': lambda L: S([(4,'pin',1)],'4 pin standard','0 (none stated)','none',False, L+'; 4 pin standard: '+CAT),
 '2ae1e0b8': lambda L: S([(6,'pin',2)],'6 pin serrated','0 (none stated)','none',False,
     L+'; 6 pin serrated: '+CAT+'. Decision 2026-11-19, Connor: keep this score. Lockwiki body: "serrated keypins, as well as serrated and serrated-spool drivers." The same page lists A1105 as 5 pins and A1165 as 6 pins. Those counts are recorded and not picked. https://www.lockwiki.com/index.php/American_Lock_1100_1200_1300'),
 '8ad36e8a': lambda L: S([(6,'pin',3)],'6 pin spool','0 (none stated)','none',False, L+'; 6 pin spool: '+CAT),
 'fb5a9eb7': lambda L: S([(7,'pin',3)],'7 pin spool','0 (none stated)','none',False, L+'; 7 pin spool: '+CAT+' ("PACLOCK 90A-PRO")'),
 '85d93eb1': lambda L: S([(5,'pin',4)],'5 pin T-pin','0 (none stated)','none',False, L+' (new pinning: serrated and spooled t-pins); 5 pin, worst = T-pin: '+CAT+' ("ABUS C83")',
     'LPU also lists "security keypins" (shape unstated); user coding takes T-pin as worst'),
}
OV.update(V2); OV.update(V2_OTHER)
NOTES['68b5a797']='(user worksheet mk_worksheets.py codes this entry n=17 spool, 5 rows -> 39; n=17 is a pick within LPU range 15-20, not a sourced count: user decision)'
NOTES['10968d37']='(user worksheet codes n=21 spool -> 47; 21 is the LPU lower bound: user decision)'
NOTES['779d74f5']='(user worksheet codes Kaba 8 3-row n=10 spool -> 24; LPU says >=9: user decision)'
NOTES['ab1e901f']='[user worksheet also codes 2x6 false gate -> 62, ignoring sprung sliders; conflicts with t1u sprung-slider rule]'
# ---------------- sourced overrides: v3 (approved decisions 2026-11-11) ----------------
LW='https://web.archive.org/web/2024/https://www.lockwiki.com/index.php/'
LW2='https://web.archive.org/web/2/https://www.lockwiki.com/index.php/'
TWIN6=LW+'ASSA_Twin_6000 (6 pins + 5 side pins serrated above/below true gate; US 4,393,673)'
FICH=LW+'Fichet_480 ("480 (or 450, 481-484)": 10 wafers, 5 per side, each side its own sidebar, false gates); http://protectvol.online.fr/484.html (10 garnitures, 5 per side, 2 sidebars)'
MERS=LW+'NATO_Mersey ("Two stacks of levers that are operated in parallel"; "The majority of levers have at least 1, if not 2, false gates")'
MERS_BLK=LW+'NATO_Mersey (10-lever: "the extra locking mechanism of the later model mersey 10 levers"; "The ability of the lever pivot is a key part of the bolt blocking mechanism")'
BLAZE='https://www.mattblaze.org/photos/misc/wecolock/ (teardown: 30C "eight levers"; "false gate below the true gate"; serrated "tumbler lock" "fixes the levers in place once they have reached their keyed heights but before the fence makes contact" - "included in most 30C locks")'
DET='https://daniellucian.com/library/chubb-detector-lock/ (1847 "Definitive" Detector lock: over-lifted lever traps detector lever, bolt immobilised); https://historyinportsmouth.co.uk/people/Chubb%20Locks%20from%201818.pdf (detector mechanism)'
MIWA9='https://online.flipbuilder.com/bnqk/lhtg/files/basic-html/page69.html (MIWA catalogue: U9 rotary tumblers, 4 depth steps)'
MIWAPR='https://online.flipbuilder.com/bnqk/lhtg/files/basic-html/page70.html (MIWA catalogue: PR 11 rotary tumblers, main 4-step, side 2-step, "anti-picking" tumblers)'
V3 = {
 '55053299': lambda L: U('shape of slider row not stated. Lockwiki ASSA Twin 6000: 5 side pins are serrated above and below the true gate. Serrations are not a slider rank (Connor, 2026-11-19). A false gate is not stated.',
     TWIN6),
 '104776ef': lambda L: U('shape of slider row not stated. Lockwiki ASSA Twin 6000: 5 side pins are serrated above and below the true gate. Serrations are not a slider rank (Connor, 2026-11-19). A false gate is not stated.',
     TWIN6),
 'c8694f3a': lambda L: S([(6,'pin',5),(5,'slider',6)],'6 pin gin+undercut milling x 5 finger pin (slider) false gate','0 (none stated)','none',False,
     L+' (gin drivers, undercut milling, 6 stacks, 5 side pins); finger pins with false gates above and below true gate: '+LW2+'ASSA_Twin_V-10',
     'non-rotating finger pins treated as sliders. R27 (2026-11-19) uses the same treatment for rotating finger pins and marks those scores provisional. This row predates R27 and stays 55.'),
 '340154fa': lambda L: S([(5,'wafer',6),(5,'wafer',6)],'5 wafer false gate x 5 wafer false gate (2 sidebars)','0','none',False,
     L+' (False gates, 0 mastered); 2x5 wafers, 2 sidebars, no fence blocker documented: '+FICH),
 '4abcb403': lambda L: S([(4,'wafer',6),(5,'wafer',6)],'4 wafer false gate x 5 wafer false gate (10 - 1 mastered)','1','none',False,
     L+' (False gates, 1 mastered lever); 2x5 wafers: '+FICH, 'mastered element removed from one row (rows symmetric)'),
 'f29a212f': lambda L: S([(14,'lever',7)],'14 lever false gate','0 (none stated)','lever +1 -> 7; bolt-lock blocker x4',True, L+' (14 lever); false gates and bolt locking mechanism: '+MERS,
     '3.1.0 counts the bolt-locking mechanism as a blocker. Check 72 -> 82.'),
 '4f2ed774': lambda L: S([(10,'lever',7)],'10 lever false gate','0 (none stated)','lever +1 -> 7; bolt-block blocker x4',True,
     L+' (10 lever); false gates: '+MERS+'; blocker: '+MERS_BLK, 'Lockwiki: bolt-block present in later 10-lever iterations (LPU entry does not name iteration)'),
 '5a4310d5': lambda L: S([(8,'lever',7)],'8 lever false gate','0 (none stated)','lever +1 -> 7; lever-freeze (tumbler lock) blocker x4',True,
     L+' (Cabinet lock, Curtain); n=8, false gate, lever-freeze: '+BLAZE, 'positions kept at table s=5 (Blaze 6 depths is not a manufacturer figure)'),
 '72215ba4': lambda L: S([(5,'lever',7)],'5 lever false gate','0 (none stated)','lever +1 -> 7; detector blocker x4',True,
     L+' (5 lever, False gates); detector: '+DET),
 '71c7270b': lambda L: S([(8,'rotary',6)],'8 rotary tumbler false gate','n given as unmastered','rotary tumbler (not lever, no lever +1); s=4 manufacturer',False,
     L+' (8 unmastered elements, barred False gates); rotary tumblers, s=4: '+MIWA9),
 'd1272b9f': lambda L: S([(9,'rotary',6)],'9 rotary tumbler false gate','n given as unmastered','rotary tumbler (not lever, no lever +1); s=4 manufacturer',False,
     L+' (9 unmastered elements, barred False gates); rotary tumblers, s=4: '+MIWA9),
 '91f40022': lambda L: U('shape rank of rotary tumblers: no source states false gates or another ranked shape (MIWA says only "anti-picking"); n=11, s=4 sourced', L+'; '+MIWAPR),
 '5ab25363': lambda L: U('mastered count (LPU: "up to 5 additional gates for mastering" = range); pin/slider row differs by generation (gen1 1 active ball pin, gen2 passive sliders). Rotor rows sourced: 2 x 4 magnetic', L+'; '+LW2+'EVVA_MCS'),
 'e87f0ca2': lambda L: S([(11,'disc',7)],'11 disc false gate','0 (none stated)','disc floor 6; disc-blocking +1 -> 7',True,
     L+' (False gates, Disc controller, Disc blocker system); n=11: https://www.assaabloy.com/nz/en/solutions/products/keying-systems-and-cylinders/keying-platforms/abloy-protec2 ("Symmetrical 11 Disc")'),
 'c800618f': lambda L: S([(4,'pin',1)],'4 pin standard','0 (none stated)','none',False,
     L+'; n=4: https://www.masterlock.com/products/product/5 ("4-pin W1 cylinder"); standard pins: https://lockepedia.weebly.com/master-lock-no-5.html ("the W1 cylinder, which contains 4 standard pins")',
     'manufacturer page does not say standard; LockEpedia does'),
 'ab1e901f': lambda L: S([(6,'slider',6),(6,'slider',6)],'6 slider false gate x 6 slider false gate','0','sprung slider ranked by gate shape (provisional)',False,
     L+'; '+LW2+'BiLock_NG; '+LW2+'BiLock_FG; https://www.lockpickingforensics.com/articles/bilock.pdf',
     'PROVISIONAL. Datagram & King, Beating the BiLock: 12 pins, two rows of 6, false gates, spring-biased.'),
 '0b1a28ce': lambda L: from_bounds([apply_mastered([(4,'slider',6),(4,'slider',6)],0), apply_mastered([(4,'slider',6),(4,'slider',6)],2)],
     '2 x 4 slider false gate, mastered 0 to 2','0-2','sprung slider ranked by gate shape (provisional)',False,
     L+'; '+BILOCK8_SRC, BILOCK8_NOTE),
 '1ca633a8': lambda L: from_bounds([apply_mastered([(4,'slider',6),(4,'slider',6)],3), apply_mastered([(4,'slider',6),(4,'slider',6)],4)],
     '2 x 4 slider false gate, mastered 3 to 4','3-4','sprung slider ranked by gate shape (provisional)',False,
     L+'; '+BILOCK8_SRC, BILOCK8_NOTE),
 'e3058619': lambda L: from_bounds([apply_mastered([(6,'slider',6),(6,'slider',6)],1), apply_mastered([(6,'slider',6),(6,'slider',6)],2)],
     '2 x 6 slider false gate, mastered 1 to 2','1-2','sprung slider ranked by gate shape (provisional)',False,
     L+'; '+LW2+'BiLock_NG; https://www.lockpickingforensics.com/articles/bilock.pdf', 'PROVISIONAL. Mastered count is the LPU version.'),
 '5b60be8a': lambda L: from_bounds([apply_mastered([(6,'slider',6),(6,'slider',6)],3), apply_mastered([(6,'slider',6),(6,'slider',6)],4)],
     '2 x 6 slider false gate, mastered 3 to 4','3-4','sprung slider ranked by gate shape (provisional)',False,
     L+'; '+LW2+'BiLock_NG; https://www.lockpickingforensics.com/articles/bilock.pdf', 'PROVISIONAL. Mastered count is the LPU version.'),
 '9ed006d4': lambda L: from_bounds([apply_mastered([(6,'slider',6),(6,'slider',6)],5), apply_mastered([(6,'slider',6),(6,'slider',6)],6)],
     '2 x 6 slider false gate, mastered 5 to 6','5-6','sprung slider ranked by gate shape (provisional)',False,
     L+'; '+LW2+'BiLock_NG; https://www.lockpickingforensics.com/articles/bilock.pdf', 'PROVISIONAL. Mastered count is the LPU version.'),
 'f70b9b33': lambda L: from_bounds([apply_mastered([(6,'slider',6),(6,'slider',6)],7), apply_mastered([(6,'slider',6),(6,'slider',6)],8)],
     '2 x 6 slider false gate, mastered 7 to 8','7-8','sprung slider ranked by gate shape (provisional)',False,
     L+'; '+LW2+'BiLock_NG; https://www.lockpickingforensics.com/articles/bilock.pdf', 'PROVISIONAL. Mastered count is the LPU version.'),
 '533c7408': lambda L: S([(6,'slider',6),(6,'slider',6)],'6 slider false gate x 6 slider false gate','0','sprung slider ranked by gate shape (provisional)',False,
     L+' (False gates, 0 mastered); 2 sidebars x 6: '+LW2+'EVVA_Dual',
     'PROVISIONAL. Lockwiki calls the sliders spring-biased. LPU does not use the sprung-slider tag.'),
 '1e197456': lambda L: from_bounds([apply_mastered([(6,'slider',6),(6,'slider',6)],m) for m in (1,4)],
     '2 x 6 slider false gate, mastered 1 to 4','1-4','sprung slider ranked by gate shape (provisional)',False,
     L+'; '+LW2+'EVVA_Dual', 'PROVISIONAL. Mastered count is the LPU range 1-4.'),
}
OV.update(V3)
NOTES.pop('ab1e901f',None)
# Black-belt deep search (2026-11-19). Counts below are published. A missing shape, an open end, or a conflict stays unscored.
MIWA_LB='https://online.flipbuilder.com/bnqk/lhtg/files/basic-html/page72.html'
MIWA_WR=('https://www.miwa-lock.co.jp/miwa_smartphone/tec/products/webcatalog.html/search/displayimage'
    '?download_name=WR%E3%82%B7%E3%83%AA%E3%83%B3%E3%82%BF%E3%82%99%E3%83%BC202504.pdf'
    '&f=%2F2025-04-01%2Fbc8416c39192ec5f28b67cca196a70ecc5b1105b.pdf')
BLACK_DEEP = {
 'a2bd7f1e': lambda L: S([(13,'slider',6)],'13 slider false gate','0 (none stated)','none',False,
     MIWA_LB+' (MIWA catalogue p72: 13 columns, 13 tumblers; grooved anti-pick tumblers, true notch hard to distinguish; two locking bars)'),
 'ccdbffbf': lambda L: S([(8,'slider',6),(8,'slider',6)],'8 slider false gate x 8 slider false gate','0 (none stated)',
     'sprung slider ranked by gate shape (provisional)',False,
     MIWA_WR+' (MIWA WR catalogue: 8 columns x 2 rows = 16 tumblers; anti-pick groove drawn apart from the notch; tumbler springs; two locking bars)',
     'PROVISIONAL. Two rows multiplied. Sprung, ranked by the gate groove.'),
 '00cf7717': lambda L: U('pin/dimple shape not stated (n=12 in 3 rows; Sargent Keso F1 catalogue). No driver shape.',
     'https://zensupply.com/content/sargent/sargent_keso_f1_key_system_catalog.pdf'),
 '33056c0f': lambda L: U('shape of pump row not stated (n=6 round tumblers; TOOOL F3D). "Round" is not a rank.',
     'https://toool.nl/images/f/fe/The_Fichet_F3D_High_Security_Lock_Mechanism.pdf'),
 'c0af45f4': lambda L: U('shape of pump row not stated (n=6 round tumblers; TOOOL F3D). Indoor and outside are not given separate shapes.',
     'https://toool.nl/images/f/fe/The_Fichet_F3D_High_Security_Lock_Mechanism.pdf'),
 '362d0dee': lambda L: U('shape of lever row not stated (n=8, forum "8 gorges"). No false-gate statement for this lock.',
     'https://forum.serrurerie.info/les-coffres-forts/coffre-fort-chubb/30/'),
 '7ea33803': lambda L: U('pin/dimple shape not stated (n=18 pin tumblers; dealer states Q-18 is the 18-tumbler predecessor of F-22). Anti-pick pins are not a rank. Direction count on the same page conflicts (4 and 5).',
     'https://mazken.jp/mazken/goods/shibutani/q_18.htm'),
 '234a8ca8': lambda L: U('n: sources conflict (dealer and locksmith pages: 5 directions, 22 pin tumblers; one gut write-up: 4 directions, 18 pins populated). Anti-pick pins are not a rank.',
     'https://mazken.jp/mazken/goods/shibutani/index.htm'),
 '78336fc0': lambda L: U('pin/dimple shape not stated (n=5 for the door/deadbolt; Bowley Kickstarter. The 9-pin figure is the later padlock core, a different product).',
     'https://www.kickstarter.com/projects/2136537678/bowley-lock-company-inc-high-security-padlock-mode'),
 '3c73c705': lambda L: U('n: sources conflict (Lockwiki teardown: 9 keypins in 2 rows; DOM brochure: 10 pin tumblers plus 1 locking-shaft tumbler, 11 active). Shark-fin and torpedo keypins are not in the rank table.',
     'https://www.dom-security.com/uk/en/-/media/DOM/DOM-Global/Files/DOM-ix-TwinStar/broschure_TwinStar_EN.pdf'),
 '23437955': lambda L: U('pin/dimple shape not stated (n=20, 3 directions; WEST 917 manufacturer page). Anti-picking pins are not a rank.',
     'https://west-lock.co.jp/products/dimplecylinder/dimple_cylinder_917'),
 'ca6c2e4c': lambda L: U('n: sources conflict (WEST 941 product page: 32 pins in 5 directions; WEST news page: up to 32 pins). Anti-picking pins are not a rank. Open-ended end is not scored.',
     'https://west-lock.co.jp/products/dimplecylinder/dimple_cylinder_941'),
 'e8c7dd5b': lambda L: U('shape not in rank table: torpedo keypins (n=15, 3 rows; Hori: the 14-million differs are the 15-pin case). "Special pins" are not a rank. T-spool is the LPU version, not a non-LPU shape source.',
     'https://hori-locks.co.jp/products/products_cylinder.html'),
 '051aa1ac': lambda L: U('pin/dimple shape not stated (n=23; gut write-up: "23 pins, all security key pins, all security drivers"). "Security" is not a rank. Row count not stated.',
     'https://www.reddit.com/r/lockpicking/comments/1m3mdus/gsk_x24_picked/'),
 '3ca098da': lambda L: U('n (open-ended: GOAL catalogue, up to 24 pins, up to 5 depths, 3 directions). Anti-picking upper pins are not a rank.',
     'http://www.goal-lock.com/wp/wp-content/uploads/2019/10/GA-28_P.37-GVcylinder.pdf'),
 '6c0ec943': lambda L: U('shape of lever row not stated (n=14 levers, 12 rekeyable; Lockwiki). The article text does not say false gates.',
     'https://www.lockwiki.com/index.php/Opnus_Memolis'),
 'e151c916': lambda L: U('shape of lever row not stated (n=14; pick write-up title "14 levers"). No false-gate sentence for the MMXII. Memolis is a different LPU row.',
     'https://www.reddit.com/r/lockpicking/comments/13hzx4j/opnus_mmxii_picked_14_levers_of_hell/'),
 '0b604114': lambda L: U('shape of slider row not stated (2 rows of 6 sliders; video title on The Lock Sportscast ep. 79). No false-gate statement.',
     'https://www.thelocksportscast.com/79'),
 '2181e10d': lambda L: U('n: sources conflict (Science Museum: one Invincible with the keyway cut in eight levers; another Invincible is a six-lever double-bolt). Neither object is identified as this single-bitted row, and neither states false gates.',
     'https://collection.sciencemuseumgroup.org.uk/objects/co50270/chatwood-invincible-patent-pivoted-stump-safe-lock'),
 'f87db705': lambda L: U('wafer pair interaction not in rank table (gut write-up: 16 independent wafer elements, 12 in left/right pairs, plus two curtains, in a 12-high stack). Not scored.',
     'https://www.reddit.com/r/lockpicking/comments/1bjsv6l/kromer_protector_bp55k_pick_gut/'),
 '6d2555aa': lambda L: U('n: sources conflict (Lockwiki: 12 sliders; Australian Lock Company: a 14th and a 15th element added to the 16.8-million-combination BiLock). The extra elements are not stated as sliders in the two rows.',
     'https://www.australianlock.com.au/bilock_exclusive'),
 'c1026783': lambda L: U('n (open-ended, and the bounds conflict: locksmith pages "up to 19 pins"; ALPHA page for the Forst cylinder "up to 22 pins"). Anti-picking pins are not a rank.',
     'https://www.kk-alpha.com/lock/security/'),
}
OV.update(BLACK_DEEP)
# R27 (2026-11-19): rotating finger pins are sliders. Score only when every other input is sourced.
TWIN_COMBI='https://web.archive.org/web/20250815130350/https://lockwiki.com/index.php/ASSA_Twin_Combi'
TOOOL_CUT='https://toool.nl/images/f/f9/Cutaway1.pdf'
R27 = {
 '7168d463': lambda L: U('shape of slider row not stated (R27). Lockwiki: 6 pin-tumblers, spool drivers and counter-milling, and 5 rotating finger pins. The finger pins are serrated, not false-gated. Serrations are not a slider rank.',
     TWIN_COMBI),
 '63a9a2b1': lambda L: U('shape of slider row not stated (R27). LPU version: 6 pins and 5 finger pins, barrel drivers, serrated/threaded milling. No source states a false gate on these finger pins. The Twin Combi Lockwiki count was not copied onto this row.',
     L),
 '108549ba': lambda L: U('shape not in rank table: tapered drivers. R27 would rank the finger pins as sliders. Counts conflict: LPU version is 6 pins and 5 finger pins; the TOOOL wave-type SK6 cutaway is 5 pin pairs and 4 finger pins with false grooves. Not scored.',
     L+'; '+TOOOL_CUT),
 'fb51b475': lambda L: U('n (pin count and finger-pin count not stated). R27 would rank the rotating finger pins as sliders. The version only says gin drivers. The Twin Combi 6+5 figure is the spool Combi, not this gin row.',
     L),
}
OV.update(R27)
MIWA_LS7='https://online.flipbuilder.com/bnqk/lhtg/files/basic-html/page512.html'
MIWA_EC='https://online.flipbuilder.com/bnqk/lhtg/files/basic-html/page955.html'
BLAZE_BRAMAH='https://www.mattblaze.org/photos/misc/bramah/'
SG4440_VIDEO='https://www.youtube.com/watch?v=hpRT83gquZg'
VIGIE_DEALER='https://www.touteslesserrures.fr/produit/serrure-heracles-3-points-pericles-vigie/'
# Red decisions (2026-11-19, Connor): text for the rows they touch.
BRAMAH_MISSING=('shape of slider row not stated (recoded from pump to slider, decision 2026-11-19). Matt Blaze, "Bramah Locks" (2003): '
    '"The current design uses seven sliders", n=7. Blaze says a shallow false notch is "usually also present". '
    '"Usually" is not a stated shape for this row. LPU tags the row Pump/push.')
SG_SERIES_MISSING=('n (part count not stated) for the 4440 series. The one teardown count (5 guard + 6 renter levers) is a single specimen. '
    'It is its own row, 2ff8a738-specimen (decision 2026-11-19).')
SG_SPECIMEN_MISSING=('shape of lever row not stated (no false gate stated for this specimen). Specimen in the picker\'s video description: "This model picked was an 11 Lever lock: 5 serrated levers w/ smooth bolt stump on guard side + 6 serrated levers w/ matching serrated bolt stump on renter side." '
    'Serrated is not a lever rank in the scorer. The LPU false-gate tag is on the series row, not this specimen. Series is 2ff8a738.')
RED = {
 '814c5368': lambda L: S([(7,'slider',6)],'7 slider false gate','0 (none stated)','sprung slider ranked by gate shape (provisional)',False,
     MIWA_LS7+' (MIWA catalogue: 7 columns of variable tumblers; grooved anti-pick tumblers, true notch hard to distinguish)',
     'PROVISIONAL. LPU tags sprung sliders. Gate shape and n are the catalogue.'),
 '9094ca58': lambda L: U('magnet tumbler count not stated. Catalogue: E6 key has 6 dimples; 83EC has 4. A locksmith reads the dimples as pin count. This row is E6. 83EC is 9094ca58-83ec.',
     MIWA_EC),
 '9c5f4539': lambda L: U('n: sources conflict (LPU version in data/lpu_snapshot.json: "7 pins, euro profile"; dealer: "Cylindre Héraclès à pompe 6 ailettes"). Both recorded (decision 2026-11-19). Shape of the pump row is not stated.',
     L+'; '+VIGIE_DEALER),
 '2ff8a738': lambda L: U(SG_SERIES_MISSING, L),
 'c640fe2c': lambda L: U(BRAMAH_MISSING, BLAZE_BRAMAH+' (Figures 1-2: seven sliders; Figures 11-12: true notch and false notch)'),
 'b8350901': lambda L: U('shape not in rank table: butterfly discs. A high-security catalogue says ABUS Plus locks typically have 10 discs. "Typically" is not an exact count.',
     'https://dokumen.pub/download/catalogue-of-high-security-locks-v100-1nbsped.html'),
 '169b80e3': lambda L: U('shape of lever row not stated (no false-gate source for the Praetor B). n also conflicts, both recorded (decision 2026-11-19): LPU version in data/lpu_snapshot.json (fetched 2026-11-10) is "10 levers"; the v2.3-era LPU extract archive/v2.3-research/lpu_index_926.json is "11 lever".',
     L+'; archive/v2.3-research/lpu_index_926.json'),
 '4223eb26': lambda L: U('n (open-ended: ALPHA, 12 to a maximum of 20 pins, 4 directions). Anti-picking pins stay unranked.',
     'https://www.kk-alpha.com/lock/mechanical/fblock.html'),
 '17d41d80': lambda L: U('n (open-ended: Vachette AXI\'TEC, up to 29 pins on 5 rows). Pin shape is not stated.',
     'https://www.assaabloy.com/fr/fr/documents/export/produits-aux-standards-europeens/cylinders.pdf'),
 '1459e2c6': lambda L: S([(4,'slider',6),(4,'slider',6)],'4 slider false gate x 4 slider false gate','0','none',False,
     'https://www.lockwiki.com/index.php/ASSA_Desmo (8 free-floating sliders, two groups of 4, each group its own sidebar, true and false gates); https://assamow.com/desmow-rev-1.4.pdf'),
 '594b1a1c': lambda L: S([(9,'disc',6)],'9 disc false gate','0 (none stated)','disc floor 6',False,
     'https://www.reddit.com/r/lockpicking/comments/c4ikmo/gerda_hss_disc_detainer_lock_picked_with_the/ (picker: "9 discs with false gates")'),
 '93c49314': lambda L: U('shape of slider row not stated. LPU version: 10 sliders, no mastered pins. The 8-slider Desmo false gates are not copied onto the RCX (decision 2026-11-19).',
     L),
 'b8350900': lambda L: U('n (part count not stated). False gates are tagged. No source states an exact disc count for the non-butterfly Plus. "Typically 10" and "I believe eight" are not accepted (decision 2026-11-19).',
     L),
 'c9d6d06d': lambda L: U('n (part count not stated). No source states an exact X-Plus disc count. "I believe it has eight discs" is not accepted (decision 2026-11-19).',
     L),
 '8625f848': lambda L: U('shape of lever row not stated. Counts conflict, both recorded, neither picked (decision 2026-11-19): data/lpu_snapshot.json version is "7 lever"; Safe Ventures lists a pick for the "3007 8 & 11 Lever". No false-gate source.',
     L+'; https://public.safeventures.com/tools/125_lowe-&-fletcher-3007-8-&-11-lever-pin-&-pipe-pick/'),
 'b9b7ba7c': lambda L: U('shape of lever row not stated. n conflicts, both recorded (decision 2026-11-19): data/lpu_snapshot.json version is "7 lever"; Niche Locks lists the A71111 President as "8 Lever". No false-gate source. The additional control lever is not an R17 blocker.',
     L+'; https://www.nichelocks.com/Security-Products/Locking-Product/Miscellaneous/Safe-Lock/Mauer-A71111-Mauer-President-Safe-Lock-ZP-8-Lever-120mm-Keys'),
 '58cbc037': lambda L: U('mastered count is a range (with False gates, 4-6 mastered levers). Kept as levers (decision 2026-11-19). The wafer recode of the 0- and 1-mastered rows is not copied.',
     L),
}
OV.update(RED)
# Blue audit (2026-11-19). Counts below are recorded. None of them is scored.
BRAVUS='https://www.profilzylinder-shop.de/assets/downloads/abus-bravus.pdf'
LOCKWOOD_334='https://www.lockwiki.com/index.php/Lockwood_334_series'
BRAVUS_1000_MISSING=('shape not in rank table: trap element. ABUS catalogue, Bravus.1000: "6 spring-loaded locking elements." '
    'Trap element is not a rank. Bravus.2000 is ea0efaca-2000. Bravus.3000 is ea0efaca-3000.')
BRAVUS_2000_MISSING=('shape not in rank table: trap element. ABUS catalogue, Bravus.2000: "10 spring-loaded locking elements in two rows." '
    'Trap element is not a rank. Bravus.1000 is ea0efaca.')
BRAVUS_3000_MISSING=('n (open-ended) and trap element is not a rank. ABUS catalogue, Bravus.3000: "10 spring-loaded locking elements and up to 6 coded pins on three locking rows." '
    '"Up to" is not exact. Bravus.1000 is ea0efaca.')
LOCKWOOD_PARENT_MISSING=('n (part count not stated) for Lockwood 356S63, 214A40, 215A40, and 270S70. '
    'The 334 series is 331c9d36-334. Its count is not copied here.')
LOCKWOOD_334_MISSING=('shape of the pin row conflicts, both recorded, neither picked. Lockwiki Lockwood 334 series: "5 pins, and can be repinned to 6" and shallow spools except one standard pin. '
    'A picker write-up of one 334B45 says five spool drivers and no standard driver. Not copied onto 356S63, 214A40, 215A40, or 270S70.')
BLUE = {
 'ea0efaca': lambda L: U(BRAVUS_1000_MISSING, BRAVUS),
 'f96de7cc': lambda L: U('pin shape not in rank table: anti-picking pins. ABUS D10PS: "10 locking elements in 2 independent rows of pins" and "Anti-picking pins." Anti-picking pins stay unranked.',
     'https://www.abus.com/int/Consumer/Door-security/Door-cylinders/D10PS'),
 '779e7dcb': lambda L: U('n is not applied to this combined row. Yale 500 series: "5 pins" and "Anti pick." Anti-picking pins stay unranked. Yale B is not identified as that cylinder.',
     'https://www.yalehome.com/it/en/products/mechanical/cylinders/standard-pin-tumbler-cylinders/double-euro-profile-cylinders/500-series'),
 '18f3c21f': lambda L: U('n conflicts, neither picked. An EVVA description: "5 or 6 active, spring-loaded scanning elements," and mushroom pins in the compact design. Lockwiki: the EPS "uses six pin tumblers." A dealer page for EPS-5 says a 5-pin system. Mushroom is rank 3 (R28). The count still conflicts, and the LPU trap element is not a rank.',
     'https://www.lockwiki.com/index.php/EVVA_DPS'),
 'da54208c': lambda L: U('pin shape not in rank table: trap element. Lockwiki: the DPS "uses five pin-tumblers and a single sidebar." The sidebar is not tagged on this row and has no position count. The five is not scored.',
     'https://www.lockwiki.com/index.php/EVVA_DPS'),
 'eec4bd4a': lambda L: U('pin shape not in rank table: anti-picking elements, and a gut names torpedo pins. DOM ix 5KG catalogue: 5 active locking elements and 4 anti-picking elements. A specimen gut names torpedo key pins. Torpedo and anti-picking pins are not a rank.',
     'https://www.dom-security.com/de/en/products/dom-ix-5kg; https://wiki.koksa.org/DOM_ix_5KG', blk='y'),
 '7786832f': lambda L: U('n conflicts, neither picked. A Fontaine pump key page: "pompe 5 ou 7 paillettes" and "7 barrettes de contrôle." No false-gate statement for this lock.',
     'https://minute-cle.com/cles-a-pompe/cle-fontaine-modele-pompe/'),
 '331c9d36': lambda L: U(LOCKWOOD_PARENT_MISSING, LOCKWOOD_334),
 'aa7fc00e': lambda L: U('pin shape not in rank table. LPU version: 5 pin. Overmilling and a brochure\'s "special tumbler pins" are not a rank. That brochure also offers 5, 6, or 7 tumbler pins. The 6- and 7-pin cylinders are not this row.',
     'https://abcdocz.com/doc/1296412/gege-pextra-brochure'),
 'f9aceec0': lambda L: U('pin shape not in rank table: variable shape drivers. CISA C3000: "6-pin key bitting system" and "Variable shape hardened steel drivers."',
     'https://slotenmakergeert.be/c3000s.pdf'),
 '7128b1da': lambda L: U('pin shape not in rank table: picking-resistant counterpins. ISEO F6: "6 pins" and "2 picking-resistant counterpins." Picking-resistant pins stay unranked.',
     'https://www.iseo.com/en/products/mechanical/cylinders/cylinders-with-vertical-key/f6'),
 '6e0bfdd2': lambda L: U('pin shape not stated, and the dimple row count is not stated. Mul-T-Lock: "7-pin tumbler mechanism." The service manual: "7 chambers, 7 plug pins and 7 body pins." The Integrator plug pin is not a ranked shape.',
     'https://www.mul-t-lock.com/us/en/products/key-platforms/integrator'),
 '2c9d12fc': lambda L: U('n (open-ended radial pins). keyTec N-tra: "6 spring-mounted solid pin tumblers and up to 8 radial pins." "Up to" is not exact. "Solid" is not a stated standard pin.',
     'https://www.sullus.com/mwdownloads/download/link/id/178'),
 'a2a10bc7': lambda L: U('shape of lever row not stated. Locktrader: "Mechanism: 5 Lever." Carlisle Glass: "5 Brass Levers." No false-gate source for the 975. False notching on the ERA Invincible mortice is not copied here.',
     'https://www.locktrader.co.uk/era-975-5-lever-padlock.html'),
 'c8c0ee06': lambda L: U('n (part count not stated) for this row. A written description of a Kryptonite Evolution says "a five disc lock." That model is not this row. The count is not copied.',
     'https://www.reddit.com/r/lockpicking/comments/177hdvo/kryptonite_evolution_disc_detainer_picked/'),
 '69d4ef86': lambda L: U('n (part count not stated) for this row. A factory cutaway of the M3 BiLevel says both cylinders are 6 pin, with pin rotation and a sidebar, and the M3 adds a slider. Rotating pins are not a rank. That cutaway is not copied onto this row.',
     'http://mitchcapper.com/cutaways/factory/9-medeco-m3-and-m3-bilevel/'),
 '74c225d1': lambda L: S([(7,'pin',3)],'7 pin spool','0 (none stated)','none',False,
     L+'; 7 pin spool: '+CAT+' ("PACLOCK 90A-PRO"); Connor 2026-11-19 identifies this PL410 row as the PL410-PRO. PACLOCK catalog: https://paclock.com/wp-content/uploads/PACLOCK-Catalog.pdf (PL410-PRO and 90A-PRO, 7-Pin "PRO" technology)',
     'Connor 2026-11-19: the PL410 row is the PL410-PRO. Scored as 7 spool pins, same source and rank as 90A-PRO (fb5a9eb7).'),
 'ab9df828': lambda L: U('n (part count not stated) for this combined row. A written description of a Magmaus SDL50 says "10 discs." Kawaha is not given that count. The SDL50 count is not copied here.',
     'https://www.reddit.com/r/lockpicking/comments/1mq0j66/magmaus_sdl50_disc_detainer_picked/'),
}
OV.update(BLUE)
# Purple audit (2026-11-19).
DESMO_PDF='https://assamow.com/desmow-rev-1.4.pdf'
BLAZE_WE='https://www.mattblaze.org/photos/misc/wecolock/'
ASSA600_POST='https://www.reddit.com/r/lockpicking/comments/1w8ora7/assa_600_oval_with_barrel_spools_purple/'
WE29A_MISSING=('n (part count not stated) for the 29A. A post title says "Five-lever" and is not a source. Blaze gives five levers for the 29B, which is 5958a65b. That count is not copied here.')
ASSA600_MISSING=('pin shape not stated. Picker write-up body: "This lock has 6 pins and counter milling in the core." n=6 is sourced. Counter milling alone is not a rank. Barrel spools are only in the post title, and titles are not sources. Max+ and Ruko 600 are 45e3cde7-other.')
ASSA600_OTHER_MISSING=('n (part count not stated) for ASSA Max+ Restricted and Ruko 600. The oval write-up body says 6 pins and counter milling. The title is not a source. That count is not copied here. The oval is 45e3cde7.')
SMART_GENS='https://www.reddit.com/r/lockpicking/comments/10zr3di/kwikset_smartkey_advice/'
SMART_AHRENS='https://www.art-of-lockpicking.com/chris-ahrens/'
SMART_2009='https://www.locksmithledger.com/locks/article/10228872/kwikset-smartkey-is-improved'
SMART_GEN5='https://www.locksmithledger.com/keys-tools/article/55385948/for-the-locksmith-time-is-money'
SMART_GEN5PDF='https://img1.wsimg.com/blobby/go/18c3f02f-4bfa-447f-8698-3af53f0946c0/downloads/LTKSD%20and%20Kwikset%20GEN%205%20locks.pdf'
SMART_RESET='https://upfrontsolutions.biz/downloads/MySmartKeyResetToolInstructions.pdf'
SK_PARENT=('This LPU row is Gens I and II together (decision 2026-11-19). Generation I is 41f9efa2-gen1. Generation II is 41f9efa2-gen2. SC1 gen I stays dd1bf2af. Neither generation is scored.')
SK_GEN1=('slider shape is not a rank, and the count is not separated from gen II. A written note on a gen 1/2 lock says the writer removed 3 wafers and left 2. Locksmith Ledger (2009) describes an original rounded sidebar and a later longer sidebar in a V slot, with no generation number and no slider count. Ahrens: gen 1 has a V-shaped sidebar. Serrations and false notches are not a slider rank.')
SK_GEN2=('n not stated for generation II alone. The gen 1/2 wafer note is not assigned here. Ahrens says he has not handled a gen 2, that gen 2 is the KEVO, and that it is similar to gen 3. Other write-ups group gen 1 and 2 as a rounded sidebar. The conflict is recorded and not picked.')
SK_SC1=('n not stated for the SC1 gen I. The gen 1/2 specimen is not copied onto this keyway. Serrations and false notches are not a slider rank.')
SK_GEN3=('n not stated for generation III alone. Ahrens and a picker write-up: gen 3 has a square sidebar. Locksmith Ledger (2009) describes an improved V-slot sidebar and does not number it. A reset-tool page says five wafer holes and calls the square sidebar generation 4 or 3. That conflict is not picked. The system-level five is not copied. Serrations and false notches are not a slider rank.')
SK_GEN4=('n not stated for generation IV. A written note: gen 4 blocks sidebar access. A reset-tool page calls a square sidebar generation 4 or 3. No slider count is stated for gen IV alone.')
SK_GEN5=('n not stated for generation V. Locksmith Ledger: the fifth generation has a rounded sidebar, where the previous sidebar was square, and some wafer cuts read the same. A gen 5 note says depths 1, 2, and 3 look alike and compares them with gen 1-4 wafers. Neither states a slider count.')
PURPLE = {
 '039a239f': lambda L: S([(3,'slider',6),(3,'slider',6)],'3 slider false gate x 3 slider false gate','0','none',False,
     DESMO_PDF+' (6-slider variant, 3 sliders on each side, springless, each slider has two false gates)'),
 '45e3cde7': lambda L: U(ASSA600_MISSING, ASSA600_POST),
 '5958a65b': lambda L: S([(5,'lever',7)],'5 lever false gate','0 (none stated)','lever +1 -> 7',False,
     L+' (False gates); '+BLAZE_WE+' (29B: "five levers"). Blaze\'s "false gate below the true gate" figure is cited for the 30C and is not copied.'),
 'e2742f70': lambda L: U('shape of slider row not stated for the mastered variant. The Desmo overview says master keying places multiple true gates and that the author has not seen how that changes the false gates. The unmastered 8-slider gates are not copied. Mastered count is 1-3.',
     DESMO_PDF),
 'bbce33e0': lambda L: U('n conflicts, neither picked. The 2025 Anchor catalogue gives 6, 8, or 9 discs by model. A picker write-up says "11 discs with false gates" for one Anchor lock. A comment says an 820 has 12 discs; the catalogue lists the 820-2 as 9 discs.',
     'https://anchorlas.se/app/uploads/2025/10/Product-Catalogue-2025-ANCHOR-LAS.pdf'),
 'a062f1ee': lambda L: U('shape not in rank table: trap element. ABUS catalogue, Bravus.4000: "15 spring-loaded locking elements on three locking rows." Trap element is not a rank.',
     'https://www.profilzylinder-shop.de/assets/downloads/abus-bravus.pdf'),
 '06ddb074': lambda L: U(SK_GEN3, SMART_AHRENS+'; '+SMART_RESET),
 '41f9efa2': lambda L: U(SK_PARENT, SMART_GENS),
 'dd1bf2af': lambda L: U(SK_SC1, SMART_GENS),
 '9982c0eb': lambda L: U('dimple row count not stated. LPU version: "9-pins, mushroom drivers." n=9 and mushroom are stated. Mushroom is rank 3 (R28). A dimple lock still needs a stated row count.',
     L),
}
OV.update(PURPLE)
# Orange audit (2026-11-19).
EASI='https://brass-works.co.uk/eurospec-ldb5530pvd-easi-t-5-lever-deadlock-bs-76mm-stainless-brass.html'
ORANGE = {
 '26315d0f': lambda L: S([(5,'lever',7)],'5 lever false gate','0 (none stated)','lever +1 -> 7',False,
     L+' (False gates); '+EASI+' (product details: "5 lever BS3621 mortice deadlock"; specification table: "Lock type | 5 lever mortice deadlock")'),
 '59dab099': lambda L: SM([(3,'pin',3),(2,'pin',1)],'3 pin spool + 2 pin regular','0 (none stated)','f_eff from R29',False,
     L+' (version: "3 spools, 2 regular pins")'),
 '5f600c8e': lambda L: SM([(1,'pin',3),(4,'pin',1)],'1 pin spool + 4 pin regular','0 (none stated)','f_eff from R29',False,
     L+' (version: "1 spool, 4 regular pins"). Other guts (one spool, three spools, or all standard) do not name the interior pinning and are not used.'),
 '18ecc45b': lambda L: U('n conflicts, neither picked. An ABUS 41 group sheet says "High precision 5-pin cylinder." An older book says the laminated 41 series "uses four mushroom pins." Mushroom is rank 3 (R28), but the counts conflict, so the row is not scored.',
     'https://mrlock.com/content/41group.pdf'),
 '05298f91': lambda L: U('per-type counts are not stated (R29). LPU notes: "14 pins in 4 directions, standard and mushroom drivers." The 14 is the total. How many are standard and how many are mushroom is not stated.',
     L),
 '72675596': lambda L: U('dimple row count not stated (R29). Notes: "6 pin dimple, 3 spools and 3 T pins." The 3 and 3 are stated. A dimple lock still needs a stated row count.',
     L),
 '95a9d73c': lambda L: U('per-type counts are not stated (R29). Version: "mostly standard keypins, 4 spools, 1 serrated pin." "Mostly" is not a count of the standard keypins.',
     L),
 'efca4bf9': lambda L: U('shape not in rank table: tapered. Notes: "1 tapered spool and 5 tapered drivers, keypins tapered as well." Tapered stays unranked, so R29 does not score the row.',
     L),
 'eaba4dd9': lambda L: U('n conflicts, neither picked (R29). Version: "with either 3 spools or dom pin and torpedo." "Either" is not one count, and torpedo is not a rank.',
     L),
 '01c9e8d1': lambda L: U('n conflicts, neither picked. Lockwiki: the KeyMark "uses six pin stacks" and "No security pins are used." A core listing offers KeyMark in 5 or 6 pins. X4 spool pins are a different product and are not copied.',
     'https://www.lockwiki.com/index.php/Medeco_KeyMark'),
 'd261a3ba': lambda L: U('n conflicts, neither picked. LPU version: "4 or 5 pin." Pin shape is not stated. ISEO F5 and Gera 5600 are not given separate counts.',
     L),
 '677afce6': lambda L: U('n not applied to "Eclipse (any model)." The version says "British Standard - 5 lever, 2007+." The "+" is the year, not a part count. ERA false notching is a different product and is not copied. False gates on this row are the LPU tag for a class, not one model.',
     L),
 'ea1d1d8c': lambda L: U('n (part count not stated) for Schlage Everest. A Primus Everest listing says two sets of 6 pins and a 6 finger-pin sidebar. That is a different product and is not copied.',
     'https://www.fergusonhome.com/schlage-20-740e/s1224807'),
 '096ded99': lambda L: U('barrel/gin without countermilling (not in rank table). LPU version: 5 pins.',
     L),
 'ab17daa6': lambda L: U('shape not in rank table: trap element. LPU version: 5 pin. Trap element stays unranked.',
     L),
}
OV.update(ORANGE)
# Green audit (2026-11-19). No rule change.
M410='https://www.lockwiki.com/index.php/Master_Lock_No_410'
M6835='https://solutions.masterlock.com/Technical_Literature/Master_Lock/Locks%3A_Padlocks-Keyed_and_Combination/Locks%3A_Combination_and_Keyed/Keyed%3A_Solid_Body/6835_and_S6835_Series'
A5200='https://solutions.masterlock.com/Technical_Literature/American_Lock/Padlocks/Padlocks%3A_Steel/A5200_Series'
ABUS72='https://www.lockwiki.com/index.php/ABUS_72'
BILL72='https://locklab.com/locks-to-learn-on/'
UCS='https://paclock.com/wp-content/uploads/PACLOCK-Catalog.pdf'
ABUS34_MISSING='n (part count not stated) for the 34CS55. The 72/40\'s 6 pins are not copied onto this product.'
PROSER='https://cdn.masterlock.com/masterlock/resources/documents/pdf/7000-0031_Technical_Manual.pdf'
M6835_SRC=(M6835+' (overview: "Master Lock uses a 5 spool pin tumbler cylinder." '
    'Table: 6835 is "W6000/5 pin." S6835 is "W401/6 pin." '
    'Decision 2026-11-19, Connor: the spool sentence is the shape for both versions.)')
GREEN = {
 'c942490e': lambda L: SM([(5,'pin',3),(1,'pin',2)],'5 pin spool + 1 pin serrated','0 (none stated)','f_eff from R29',False,
     M410+' (body: "The 410 LOTO is a 6-pin core containing 5 spools and 1 lightly serrated pin, in random positions.")'),
 '366d5f50': lambda L: S([(5,'pin',3)],'5 pin spool','0 (none stated)','none',False, M6835_SRC),
 '74a00ae3': lambda L: U('pin shape not one count. Lockwiki body: "The 72/40 has 6 pins." The 72/30 "has 5 pins" and is not this row. BosnianBill: "usually has one standard and five spool pins" and "I have also encountered these with serrated pins." "Usually" is not a count.',
     ABUS72+'; '+BILL72),
 '81fbd528': lambda L: U('pin shape not stated. The A5200 table lists "APTC12/5 pin" and "W17/5 pin." The 5 is stated. No source on that page states the driver shape.',
     A5200),
 'f54c8493': lambda L: U('pin shape not in the rank table. The PACLOCK catalog: the UCS cylinder is a "6-pin cylinder" with "stainless steel security pins" that create "false sets." A false set is not a false gate. The 90A spool score is not copied.',
     UCS),
 'ed71438c': lambda L: U('shape not in rank table: overmilling. LPU notes: "6 pins with spool drivers and overmilling." Overmilling stays unranked, so the spools are not scored.',
     L),
 '304df868': lambda L: U('shape not in rank table: pfaffenhain. Notes: "5-pin version requires Pfaffenhain barrel pin, otherwise orange."',
     L),
 '2bf16de8': lambda L: U('n not one count. The ProSeries manual says the cylinder "may be combinated with 4, 5, or 6 pins." That is a service option, not a factory count, and no pin shape is stated.',
     PROSER),
}
OV.update(GREEN)
# Yellow audit (2026-11-19). No rule change.
M140='https://solutions.masterlock.com/Technical_Literature/Master_Lock/Locks%3A_Padlocks-Keyed_and_Combination/Locks%3A_Combination_and_Keyed/Keyed%3A_Solid_Body/140_Series'
M140W='https://www.lockwiki.com/index.php/Master_Lock_No_140'
M130='https://solutions.masterlock.com/Technical_Literature/Master_Lock/Locks%3A_Padlocks-Keyed_and_Combination/Locks%3A_Combination_and_Keyed/Keyed%3A_Solid_Body/130D'
M930='https://solutions.masterlock.com/Technical_Literature/Master_Lock/Locks%3A_Padlocks-Keyed_and_Combination/Locks%3A_Combination_and_Keyed/Keyed%3A_Solid_Body/930DPF_and_930DLHPF'
YELLOW = {
 '6a51a8b7': lambda L: S([(5,'pin',1)],'5 pin standard','0 (none stated)','none',False,
     L+' (version: "5 standard pins")'),
 '2455f0ae': lambda L: U('pin shape not one count. The 140 series page says "The 4-pin cylinder prevents picking" and the table lists "W130/4 pin." Lockwiki: "may contain spooled security pins." "Older versions of the lock use one spool pin in the third chamber, more recent versions may have the spool in a random position or no spool at all." "May" is not a count.',
     M140+'; '+M140W),
 'a0d1bf97': lambda L: U('shape not in rank table: anti-bump pin. The A5200N row is "APTC12/5 pin." LPU version: "all standards + 1 anti-bump pin." Anti-bump stays unranked, so the standards are not scored.',
     A5200),
 '866660d6': lambda L: U('pin shape not stated. The 130D page says "The 4-pin cylinder prevents picking" and the table lists "W130/4 pin." 9130 EURD is on this LPU row and is not named on that page.',
     M130),
 '759d0d0f': lambda L: U('n not copied. A page for 930DPF and 930DLHPF says "The 5-pin cylinder prevents picking" and the table lists "W900/5 pin." Those model names are not this row.',
     M930),
}
OV.update(YELLOW)
# White audit (2026-11-19). No rule change. Connor scores seven Master rows.
LE5='https://lockepedia.weebly.com/master-lock-no-5.html'
LE5Q='This lock uses the W1 cylinder, which contains 4 standard pins.'
def _master4(page, cyl):
    """4 pin standard. Count is this model's page. Shape is the No. 5 sentence, by Connor's decision, and only for these seven rows."""
    return S([(4,'pin',1)],'4 pin standard','0 (none stated)','none',False,
        page+' (body: "Non-rekeyable, 4-pin '+cyl+' cylinder helps prevent picking."); '+
        LE5+' ("'+LE5Q+'"). Decision 2026-11-19, Connor: that sentence is the shape for this row only. No mastered count is stated, so n=4.')
WHITE = {
 '5a91e6a5': lambda L: _master4('https://www.masterlock.com/products/product/1', 'W1'),
 '38289b36': lambda L: _master4('https://www.masterlock.com/products/product/2', 'W1'),
 '562e964e': lambda L: _master4('https://www.masterlock.com/products/product/3', 'W1'),
 'dff62f52': lambda L: _master4('https://www.masterlock.com/products/product/4', 'W1'),
 'f10deed6': lambda L: _master4('https://www.masterlock.com/products/product/6', 'W1'),
 '79adf554': lambda L: _master4('https://www.masterlock.com/products/product/8', 'W1'),
 '4bbeeb48': lambda L: S([(4,'pin',1)],'4 pin standard','0 (none stated)','none',False,
     'https://www.masterlock.com/products/product/7 (body: "Non-rekeyable, 4-pin W7 cylinder helps prevent picking."); '+
     LE5+' ("'+LE5Q+'"). Decision 2026-11-19, Connor: the #7 uses the W7 cylinder, not the W1, and the same standard-pin sentence is still the shape. This ruling is only this row. No mastered count is stated, so n=4.'),
 '9423b4a4': lambda L: U('pin shape not stated. LPU version: "10mm (2pins)." The 2 is stated. Standard is not stated.', L),
}
OV.update(WHITE)

def append_product_splits(rows):
    """Disklock Novel, then MIWA 83EC, then the S&G 4440 specimen. Each suffix stays traceable to the LPU id."""
    rows=append_disklock_novel(rows)
    out=[]
    for r in rows:
        if r['lpu_id']=='5958a65b':
            b29=dict(r); b29['lock']='Western Electric 29B'
            out.append(b29)
            out.append(dict(lpu_id='5958a65b-29a', belt=r['belt'], lock='Western Electric 29A',
                rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
                status='UNSCORED', missing_input=WE29A_MISSING, sources=BLAZE_WE, lpu_only='no', provisional='no'))
            continue
        if r['lpu_id']=='45e3cde7':
            a600=dict(r); a600['lock']='ASSA 600 oval'
            out.append(a600)
            out.append(dict(lpu_id='45e3cde7-other', belt=r['belt'], lock='ASSA Max+ Restricted / Ruko 600',
                rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
                status='UNSCORED', missing_input=ASSA600_OTHER_MISSING, sources=ASSA600_POST, lpu_only='no', provisional='no'))
            continue
        if r['lpu_id']=='41f9efa2':
            out.append(r)
            out.append(dict(lpu_id='41f9efa2-gen1', belt=r['belt'], lock='Kwikset SmartKey generation I',
                rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
                status='UNSCORED', missing_input=SK_GEN1, sources=SMART_GENS+'; '+SMART_2009+'; '+SMART_AHRENS,
                lpu_only='no', provisional='no'))
            out.append(dict(lpu_id='41f9efa2-gen2', belt=r['belt'], lock='Kwikset SmartKey generation II',
                rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
                status='UNSCORED', missing_input=SK_GEN2, sources=SMART_AHRENS+'; '+SMART_GENS,
                lpu_only='no', provisional='no'))
            continue
        if r['lpu_id']=='06ddb074':
            out.append(r)
            out.append(dict(lpu_id='06ddb074-gen4', belt=r['belt'], lock='Kwikset SmartKey generation IV',
                rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
                status='UNSCORED', missing_input=SK_GEN4, sources=SMART_GENS+'; '+SMART_RESET,
                lpu_only='no', provisional='no'))
            out.append(dict(lpu_id='06ddb074-gen5', belt=r['belt'], lock='Kwikset SmartKey generation V',
                rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
                status='UNSCORED', missing_input=SK_GEN5, sources=SMART_GEN5+'; '+SMART_GEN5PDF,
                lpu_only='no', provisional='no'))
            continue
        if r['lpu_id']=='ea0efaca':
            b1000=dict(r); b1000['lock']='ABUS Bravus 1000'
            out.append(b1000)
            out.append(dict(lpu_id='ea0efaca-2000', belt=r['belt'], lock='ABUS Bravus 2000',
                rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
                status='UNSCORED', missing_input=BRAVUS_2000_MISSING, sources=BRAVUS, lpu_only='no', provisional='no'))
            out.append(dict(lpu_id='ea0efaca-3000', belt=r['belt'], lock='ABUS Bravus 3000',
                rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
                status='UNSCORED', missing_input=BRAVUS_3000_MISSING, sources=BRAVUS, lpu_only='no', provisional='no'))
            continue
        if r['lpu_id']=='366d5f50':
            m6835=dict(r); m6835['lock']='Master Lock 6835'
            out.append(m6835)
            s6=S([(6,'pin',3)],'6 pin spool','0 (none stated)','none',False, M6835_SRC)
            out.append(dict(lpu_id='366d5f50-s6835', belt=r['belt'], lock='Master Lock S6835',
                rows=s6['rows'], mastered=s6['mastered'], adjustments=s6['adjustments'], blocker=s6['blocker'],
                bits=s6['bits'], LDS=s6['LDS'], LDS_low=s6['LDS'], LDS_high=s6['LDS'],
                status='SCORED', missing_input='', sources=s6['src'], lpu_only='no', provisional='no',
                _rows=s6['_rows'], _blk=s6['_blk']))
            continue
        if r['lpu_id']=='74a00ae3':
            a72=dict(r); a72['lock']='ABUS 72/40'
            out.append(a72)
            out.append(dict(lpu_id='74a00ae3-34cs', belt=r['belt'], lock='ABUS 34CS55 Platinum',
                rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
                status='UNSCORED', missing_input=ABUS34_MISSING, sources=ABUS72, lpu_only='no', provisional='no'))
            continue
        if r['lpu_id']=='331c9d36':
            out.append(r)
            out.append(dict(lpu_id='331c9d36-334', belt=r['belt'], lock='Lockwood 334 series',
                rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
                status='UNSCORED', missing_input=LOCKWOOD_334_MISSING,
                sources=LOCKWOOD_334+'; https://www.reddit.com/r/lockpicking/comments/1ijhjlu/blue_belt_application_lockwood_334b45_lock_writeup/',
                lpu_only='no', provisional='no'))
            continue
        if r['lpu_id']=='2ff8a738':
            out.append(r)
            out.append(dict(lpu_id='2ff8a738-specimen', belt=r['belt'], lock='S&G 4440 (5 + 6 lever specimen)',
                rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
                status='UNSCORED', missing_input=SG_SPECIMEN_MISSING,
                sources=SG4440_VIDEO, lpu_only='no', provisional='no'))
            continue
        if r['lpu_id']!='9094ca58':
            out.append(r); continue
        e6=dict(r); e6['lock']='MIWA E6'
        out.append(e6)
        out.append(dict(lpu_id='9094ca58-83ec', belt=r['belt'], lock='MIWA 83EC',
            rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
            status='UNSCORED',
            missing_input='magnet tumbler count not stated. Catalogue: 83EC key has 4 dimples. A locksmith reads the dimples as pin count. E6 is 9094ca58.',
            sources=MIWA_EC, lpu_only='no', provisional='no'))
    return out

def append_disklock_novel(rows):
    """Split LPU 1a7a23d4. Pro keeps the teardown score. Novel is its own row."""
    out=[]
    for r in rows:
        if r['lpu_id']!='1a7a23d4':
            out.append(r); continue
        pro=dict(r)
        pro['lock']='Abloy Disklock Pro'
        out.append(pro)
        out.append(dict(lpu_id='1a7a23d4-novel', belt=r['belt'], lock='Abloy Novel',
            rows='', mastered='', adjustments='', blocker='n', bits='', LDS='', LDS_low='', LDS_high='',
            status='UNSCORED',
            missing_input='n: sources conflict (Lockwiki: Novel cylinders use 11 or 9 discs; a gallery image is a 6-disc Novel). Padlocks on the same name do not use the disc controller. No single count. Not scored.',
            sources='https://www.lockwiki.com/index.php/Abloy_Novel',
            lpu_only='no', provisional='no'))
    return out

# ---------------- main ----------------
ORDER={'Black 5':0,'Black 4':1,'Black 3':2,'Black 2':3,'Black 1':4,'Red':5,'Brown':6,'Purple':7,'Blue':8,'Green':9,'Orange':10,'Yellow':11,'White':12}
def product_lines(entries):
    par={}
    def fnd(a):
        while par.setdefault(a,a)!=a: a=par[a]
        return a
    key=lambda m:(m.get('make','')+' '+m.get('model','')).strip().lower()
    for x in entries:
        ks=[key(m) for m in x['makeModels']]
        for k in ks[1:]: par[fnd(k)]=fnd(ks[0])
    return {x['id']:fnd(key(x['makeModels'][0])) for x in entries}
def summary(A,B,br,threshold=760):
    sc=[r for r in A if r['status']=='SCORED']
    out=[f"Black+Red: SCORED {len(sc)} / UNSCORED {sum(r['status']=='UNSCORED' for r in A)} / SCORED_RANGE {sum(r['status']=='SCORED_RANGE' for r in A)}",
         f"SCORED at 55+: {sum(r['LDS']>=55 for r in sc)}; at 68+: {sum(r['LDS']>=68 for r in sc)}"]
    pl=product_lines(br); cnt=collections.Counter(); top=[]
    for r in sorted(sc,key=lambda r:-r['LDS']):
        if cnt[pl[r['lpu_id']]]<2: cnt[pl[r['lpu_id']]]+=1; top.append(r)
        if len(top)==15: break
    t=sum(r['LDS'] for r in top)
    out.append(f"Top 15 SCORED (max 2 per product line) = {t}; Grandmaster threshold {threshold}: {'reached' if t>=threshold else 'not reached'}")
    sb=sum(r['status']=='SCORED' for r in B)
    out.append(f"Other belts: SCORED {sb} / UNSCORED {sum(r['status']=='UNSCORED' for r in B)} / SCORED_RANGE {sum(r['status']=='SCORED_RANGE' for r in B)}")
    return out, top
def _prow_s(n, s, rank):
    """Same arithmetic as prow(), with s given instead of looked up. Used by --verify."""
    return prow_f(n, s, F[min(int(rank),7)])
def _score_rows(formula_rows, blocker):
    P=1
    for n,s,rank in formula_rows: P*=_prow_s(n,s,rank)
    if blocker: P*=4
    W=math.log2(P)
    return f'{W:.2f}', max(0,min(100,round(100*(W-3)/20)))
def _score_mix(parts, blocker, mastered=0):
    """parts are (n, s, rank) for one row. Every part shares s. n is net of mastered."""
    s=parts[0][1]
    active=sum(n for n,_,_ in parts)
    n=max(1, active-mastered)
    fe=sum(ni*F[min(int(rank),7)] for ni,_,rank in parts)/active
    P=prow_f(n, s, fe)
    if blocker: P*=4
    W=math.log2(P)
    return f'{W:.2f}', max(0,min(100,round(100*(W-3)/20))), fe, n
def verify_ledger(ledger_path, score_paths, verbose=True):
    """Rebuild LDS, bits, status and blocker from the ledger and diff the score CSVs.

    rank in the ledger is the rank that enters the formula (adjustments already applied).
    n is already net of mastered. Rows are multiplied. A blocker value of y multiplies by 4.
    Does not write the score files.
    """
    with open(ledger_path, newline='', encoding='utf-8') as f:
        ledger=list(csv.DictReader(f))
    by=collections.defaultdict(list)
    locks_order=[]
    for row in ledger:
        if row['lpu_id'] not in by: locks_order.append(row['lpu_id'])
        by[row['lpu_id']].append(row)
    committed={}
    for path in score_paths:
        with open(path, newline='', encoding='utf-8') as f:
            for r in csv.DictReader(f):
                committed[r['lpu_id']]=r
    mismatches=[]
    n_scored=0
    for lid in locks_order:
        rows=by[lid]
        got=committed.get(lid)
        if got is None:
            mismatches.append(f'{lid}: in the ledger, not in the score files')
            continue
        formula={}
        blocker=None
        missing=None
        mix=False
        mastered_n=0
        for r in rows:
            if r['input']=='mix' and (r['value'] or '').strip().lower() in ('y','yes','true','1'):
                mix=True
            elif r['input']=='mastered' and re.fullmatch(r'\d+', (r['value'] or '').strip()):
                mastered_n=int(r['value'])
            elif r['input'] in ('n','s','rank') and re.fullmatch(r'\d+', (r['value'] or '').strip()):
                formula.setdefault(r['row'] or '1', {})[r['input']]=int(r['value'])
            elif r['input']=='blocker':
                blocker=r['value'].strip().lower() in ('y','yes','true','1')
            elif r['input'] in ('n','rank','s'):
                missing=r['value']
        complete = formula and all(k in rec for rec in formula.values() for k in ('n','s','rank'))
        if complete and missing is None and mix:
            parts=[(rec['n'], rec['s'], rec['rank']) for rec in formula.values()]
            bits, lds, fe, nnet = _score_mix(parts, bool(blocker), mastered_n)
            n_scored += 1
            problems=[]
            if str(got['LDS'])!=str(lds): problems.append(f'LDS ledger {lds} csv {got["LDS"]!r}')
            if str(got['bits'])!=str(bits): problems.append(f'bits ledger {bits} csv {got["bits"]!r}')
            if got['status']!='SCORED': problems.append(f'status ledger SCORED csv {got["status"]}')
            csv_blk = got['blocker'].strip().lower()=='y'
            if bool(blocker)!=csv_blk: problems.append(f'blocker ledger {blocker} csv {got["blocker"]!r}')
            if 'lpu_only' in got:
                flag='yes' if any((r.get('lpu_only')=='yes') for r in rows) else 'no'
                if got['lpu_only']!=flag: problems.append(f'lpu_only ledger {flag} csv {got["lpu_only"]!r}')
            if problems:
                mismatches.append(lid+' '+got['lock']+': '+'; '.join(problems))
            continue
        if complete and missing is None:
            groups=collections.defaultdict(list)
            for key, rec in formula.items():
                m=re.match(r'(\d+)([a-z]?)$', key or '')
                suf=m.group(2) if m else ''
                idx=int(m.group(1)) if m else 0
                groups[suf].append((idx, rec['n'], rec['s'], rec['rank']))
            scored=[]
            for suf, items in groups.items():
                items.sort()
                bits, lds = _score_rows([(n,s,rank) for _,n,s,rank in items], bool(blocker))
                scored.append((lds, bits))
            scored.sort()
            lds, bits = scored[0]
            lds_hi = scored[-1][0]
            status = 'SCORED_RANGE' if lds!=lds_hi else 'SCORED'
            n_scored += 1
            problems=[]
            if str(got['LDS'])!=str(lds): problems.append(f'LDS ledger {lds} csv {got["LDS"]!r}')
            if str(got['bits'])!=str(bits): problems.append(f'bits ledger {bits} csv {got["bits"]!r}')
            if got['status']!=status: problems.append(f'status ledger {status} csv {got["status"]}')
            if 'LDS_low' in got and str(got['LDS_low'])!=str(lds): problems.append(f'LDS_low ledger {lds} csv {got["LDS_low"]!r}')
            if 'LDS_high' in got and str(got['LDS_high'])!=str(lds_hi): problems.append(f'LDS_high ledger {lds_hi} csv {got["LDS_high"]!r}')
            csv_blk = got['blocker'].strip().lower()=='y'
            if bool(blocker)!=csv_blk: problems.append(f'blocker ledger {blocker} csv {got["blocker"]!r}')
            if 'lpu_only' in got:
                flag='yes' if any((r.get('lpu_only')=='yes') for r in rows) else 'no'
                if got['lpu_only']!=flag: problems.append(f'lpu_only ledger {flag} csv {got["lpu_only"]!r}')
            if 'provisional' in got:
                flag='yes' if any((r.get('provisional')=='yes') for r in rows) else 'no'
                if got['provisional']!=flag: problems.append(f'provisional ledger {flag} csv {got["provisional"]!r}')
            if problems:
                mismatches.append(lid+' '+got['lock']+': '+'; '.join(problems))
        else:
            miss_rows=[r for r in rows if r['input'] not in ('mastered','blocker','adjustment') or not re.fullmatch(r'\d+', (r.get('value') or '').strip())]
            # UNSCORED ledger rows store the missing text in value
            stated=rows[0]['value'] if len(rows)==1 else missing
            problems=[]
            if got['status']!='UNSCORED': problems.append(f'status ledger UNSCORED csv {got["status"]}')
            if (got.get('LDS') or '')!='': problems.append(f'LDS expected blank, csv {got["LDS"]!r}')
            if stated!=(got.get('missing_input') or ''): problems.append('missing_input does not match the ledger value')
            if problems:
                mismatches.append(lid+' '+(got.get('lock') or '')+': '+'; '.join(problems))
    extra=sorted(set(committed)-set(by))
    for lid in extra:
        mismatches.append(f'{lid}: in the score files, not in the ledger')
    if verbose:
        print(f'verify: ledger locks {len(by)}, score-file locks {len(committed)}, scored from ledger {n_scored}')
        if mismatches:
            print(f'VERIFY FAIL: {len(mismatches)}')
            for m in mismatches[:50]:
                print(' ', m)
        else:
            print('verify OK')
    return not mismatches
def main():
    global d
    ap=argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--data',default=os.path.join(ROOT,'data','lpu_snapshot.json'))
    ap.add_argument('--out',default=os.path.join(ROOT,'data'))
    ap.add_argument('--check',action='store_true',help='run reference checks only')
    ap.add_argument('--verify',action='store_true',help='rebuild scores from data/inputs.csv and diff; do not write')
    a=ap.parse_args()
    if a.verify:
        scores=[os.path.join(a.out,'olrs_scores.csv'), os.path.join(a.out,'olrs_scores_other_belts.csv')]
        ledger=os.path.join(ROOT,'data','inputs.csv')
        sys.exit(0 if verify_ledger(ledger, scores) else 1)
    ok=check_refs()
    if a.check: sys.exit(0 if ok else 1)
    d=json.load(open(a.data,encoding='utf-8'))
    br=[x for x in d if x['belt'].startswith('Black') or x['belt']=='Red']
    ot=[x for x in d if x['belt'] in ORDER and x not in br]
    for E in (br,ot): E.sort(key=lambda x:(ORDER[x['belt']],name(x).lower()))
    A=append_product_splits(build(br)); B=append_product_splits(build(ot))
    os.makedirs(a.out,exist_ok=True)
    write(os.path.join(a.out,'olrs_scores.csv'),A); write(os.path.join(a.out,'olrs_scores_other_belts.csv'),B)
    lines,top=summary(A,B,br)
    print('\n'.join(lines))
    for r in top: print(f"  {r['LDS']:3d}  {r['lock'][:80]}")
    sys.exit(0 if ok else 1)
if __name__=='__main__':
    main()
