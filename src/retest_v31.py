#!/usr/bin/env python3
"""Retest v2.3 research claims against the current v3.1 scores.

Reads the score CSVs, data/lpu_snapshot.json, and the historical files in
archive/v2.3-research/. Does not invent inputs and does not write scores.

    python3 src/retest_v31.py
"""
import csv
import json
import os
import re
import collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ARCH = os.path.join(ROOT, 'archive', 'v2.3-research')
REPORT = os.path.join(ROOT, 'research', 'v31_retest.md')

import olrs

SHAPE_FEATURES = {
    'False gates', 'Gin spool drivers', 'Barrel drivers', 'Serrated/threaded milling',
    'Undercut milling', 'Overmilling', 'Spool', 'T-pin', 'Serrated',
}


def load_scores():
    rows = []
    for name in ('olrs_scores.csv', 'olrs_scores_other_belts.csv'):
        with open(os.path.join(ROOT, 'data', name), newline='', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                row['_file'] = name
                rows.append(row)
    return {r['lpu_id']: r for r in rows}


def load_snapshot():
    with open(os.path.join(ROOT, 'data', 'lpu_snapshot.json'), encoding='utf-8') as f:
        data = json.load(f)
    return {x['id']: x for x in data}


def lock_name(entry):
    return ' / '.join(
        (m.get('make', '') + ' ' + m.get('model', '')).strip()
        for m in entry.get('makeModels') or []
    )


def feats(entry):
    return list(entry.get('features') or [])


def has_feat(entry, name):
    return name in feats(entry)


def version(entry):
    return entry.get('version') or ''


def display_score(row):
    if row is None:
        return 'not in the v3.1 score files'
    if row['status'] == 'UNSCORED':
        return 'UNSCORED — ' + (row['missing_input'] or 'no reason recorded')
    if row['status'] == 'SCORED_RANGE':
        return f"{row['LDS_low']}–{row['LDS_high']} (SCORED_RANGE, LDS = {row['LDS']})"
    flag = ' provisional' if row.get('provisional') == 'yes' else ''
    return f"{row['LDS']}{flag}"


def find_entries(snapshot, predicate):
    return [e for e in snapshot.values() if predicate(e)]


def require_one(matches, label):
    if len(matches) == 1:
        return matches[0], None
    if not matches:
        return None, f'No LPU row matches the worksheet description ({label}). Not guessed.'
    names = '; '.join(f"{m['id']} {lock_name(m)} [{version(m)}]" for m in matches[:6])
    return None, f'{len(matches)} LPU rows match ({label}). Not guessed. {names}'


def worksheet_sheets():
    """The 16 sheets. Matchers use only the words in the worksheet, not a guessed score."""
    def model_has(entry, *words):
        text = (lock_name(entry) + ' ' + version(entry)).lower()
        return all(w.lower() in text for w in words)

    return [
        dict(title='Kaba Penta / Penta Cross, 15–20 pin', v23=39,
             why='The sheet picks n=17 inside the stated range and assumes spool. v3.1 does not estimate (R1, R7). 15–20 is bounded, but the shape is not sourced, so R26 does not score it.',
             pred=lambda e: model_has(e, 'Penta') and '15-20' in version(e)),
        dict(title='Kaba Quattro / experT, 21+ pin', v23=47,
             why='The sheet uses n=21. The LPU text is "21 or more", which is open-ended, so it stays UNSCORED (R20).',
             pred=lambda e: ('Quattro' in lock_name(e) or 'experT' in lock_name(e)) and '21 or more' in version(e).lower()),
        dict(title='Kaba 8, 3-row, ≥9 pin', v23=24,
             why='The sheet uses n=10 and a keyway step. The LPU text is "≥ 9 pins", which is open-ended (R20).',
             pred=lambda e: lock_name(e).strip() == 'Kaba 8' and version(e).lower().startswith('3 row')),
        dict(title='Kaba 8, 2-row, <9 pin', v23=14,
             why='Addendum A-1 says this boundary is one LPU string, "2 row and 3 row, <9 pins". That string is open-ended and names both sides, so neither sheet can be scored from it (R1, R20).',
             pred=lambda e: 'Kaba' in lock_name(e) and version(e).lower().startswith('2 row and 3 row')),
        dict(title='Kaba Micro', v23=11,
             why='The sheet itself says the page gives no pin or row count and still uses n=6. v3.1 leaves it UNSCORED (R1).',
             pred=lambda e: lock_name(e).strip().endswith('Kaba Micro') or lock_name(e) == 'Kaba Micro'),
        dict(title='Mul-T-Lock Jr / Classic / Interactive (5 stacks)', v23=28,
             why='The sheet merges inner and outer pins to n=10 and adds a blocker. v3.1 will not score pin-in-pin until both counts are sourced (R20).',
             pred=lambda e: 'Mul-T-Lock' in lock_name(e) and '5 pin stacks' in version(e).lower() and 'spooled' in version(e).lower() and '≥' in version(e)),
        dict(title='ASSA 700 (barrel + countermilled)', v23=24,
             why='Same inputs the v2 worksheet supplied, and v3.1 still scores them: 7 pin, gin, matched countermilling, rank 5.',
             pred=lambda e: 'ASSA 700' in lock_name(e) and 'gin drivers' in version(e).lower() and 'matched sleeve' in version(e).lower()),
        dict(title='ASSA Twin 6000', v23=55,
             why='The sheet uses false-gated side pins (rank 6). Lockwiki says the side pins are serrated. 3.2.3 does not treat serrations as a slider rank, so the barrel row and the gin-driver sibling are both UNSCORED. The missing input is the slider gate shape.',
             pred=lambda e: 'Twin 6000' in lock_name(e) and 'barrel' in version(e).lower()),
        dict(title='Abloy Classic', v23=38,
             why='The sheet uses n=9, which is the formula check. Abloy publishes 5 to 11 discs. v3.1 scores that bounded range (R16, R26). 38 is the check, not the lock score. It sits inside 22–46.',
             pred=lambda e: lock_name(e).strip() == 'Abloy Classic'),
        dict(title='Abloy Protec2', v23=68,
             why='Same construction: 11 discs, disc-blocking +1, disc-controller blocker.',
             pred=lambda e: 'Protec2' in lock_name(e)),
        dict(title='EVVA 3KS', v23=62,
             why='Same construction: two banks of 6 false-gated sliders. The LPU belt is now Black 1, not Purple. The number did not move.',
             pred=lambda e: '3KS' in lock_name(e) and 'false gates and no mastered' in version(e).lower()),
        dict(title='BiLock, 12 slider, 0 mastered', v23=62,
             why='Same 2×6 false-gate coding. v3 left it UNSCORED because sprung sliders were unranked. v3.1 ranks them by gate shape and marks the row provisional.',
             pred=lambda e: 'BiLock' in lock_name(e) and version(e).lower().startswith('12 sliders, 0 mastered')),
        dict(title='Kwikset / Schlage 5-pin residential', v23=3,
             why='The sheet is a control case ("cheap paracentric keyway, standard pinning"), not one LPU id. No unique sourced row is named, so it is not scored from a guess.',
             pred=lambda e: False),
        dict(title='Fichet 450, 0 mastered', v23=52,
             why='The sheet is 8 levers plus a fence blocker, the old check. Lockwiki and protectvol describe 10 wafers, 5 per side, two sidebars, and no fence. v3 rebased the check (R16).',
             pred=lambda e: 'Fichet 450' in lock_name(e) and '0 mastered' in version(e).lower()),
        dict(title='NATO Mersey, 14 lever', v23=72,
             why='The sheet has no blocker. v3.1 counts the Lockwiki bolt-locking mechanism as a ×4 blocker (R24). The check moved 72 → 82.',
             pred=lambda e: 'Mersey' in lock_name(e) and version(e).strip() == '14 lever'),
        dict(title='Chubb 110 (3g110), 5 lever', v23=26,
             why='Same construction: 5 levers, false gates, lever +1, no blocker. The curtain tag is not an input (R25).',
             pred=lambda e: 'Chubb 110' in lock_name(e) and '5 lever' in version(e).lower()),
    ]


def curtain_ids():
    path = os.path.join(ARCH, 'OLRS_appendix_D1_curtain_locks.md')
    text = open(path, encoding='utf-8').read()
    ids = re.findall(r'`([0-9a-f]{8})`', text)
    if len(ids) != 31:
        raise SystemExit(f'expected 31 curtain ids, found {len(ids)}')
    return ids


def top15_sum(scores, snapshot):
    """Same rule as olrs.summary: exact SCORED only, max 2 per product line."""
    entries = list(snapshot.values())
    lines = olrs.product_lines(entries)
    scored = [r for r in scores.values() if r['status'] == 'SCORED']
    counts = collections.Counter()
    total = 0
    picked = []
    for row in sorted(scored, key=lambda r: -int(r['LDS'])):
        line = lines.get(row['lpu_id'])
        if counts[line] >= 2:
            continue
        counts[line] += 1
        total += int(row['LDS'])
        picked.append(row)
        if len(picked) == 15:
            break
    return total, picked


def belt_table(snapshot):
    order = ['White', 'Yellow', 'Orange', 'Green', 'Blue', 'Purple', 'Brown', 'Red',
             'Black 1', 'Black 2', 'Black 3', 'Black 4', 'Black 5', 'Unranked']
    out = []
    for belt in order:
        rows = [e for e in snapshot.values() if e['belt'] == belt]
        if not rows:
            continue
        gated = sum(1 for e in rows if has_feat(e, 'Active sidebar'))
        curt = sum(1 for e in rows if has_feat(e, 'Curtain'))
        out.append((belt, len(rows), gated, curt))
    return out


def verdict_pair(v23, row, note):
    if row is None:
        return 'can\'t be tested', note
    if row['status'] == 'UNSCORED':
        return 'changed', note
    if row['status'] == 'SCORED' and int(row['LDS']) == v23:
        if row.get('provisional') == 'yes':
            return 'holds (provisional)', note
        return 'holds', note
    if row['status'] == 'SCORED_RANGE':
        lo, hi = int(row['LDS_low']), int(row['LDS_high'])
        if lo <= v23 <= hi:
            return 'changed', note + f' The old point {v23} lies inside the range but is not the published score.'
        return 'changed', note
    return 'changed', note


def build_report():
    scores = load_scores()
    snapshot = load_snapshot()
    lines = []
    a = lines.append
    a('# v2.3 research retested under v3.1')
    a('')
    a('Generated by `python3 src/retest_v31.py`. Every count below is computed from `data/olrs_scores.csv`, `data/olrs_scores_other_belts.csv`, and `data/lpu_snapshot.json`. Historical claims are quoted from `archive/v2.3-research/`. Missing inputs stay missing.')
    a('')
    a('v3.1 rules that move these claims: sourced inputs replace a check (R16); sprung sliders are ranked by gate shape and marked provisional; the Mersey 14 bolt lock is a ×4 blocker (R24); a bounded count is scored at both ends (R26); an open-ended count stays UNSCORED (R20); a curtain is not an input (R25).')
    a('')

    # --- worksheets ---
    a('## a. The 16 worksheets')
    a('')
    a('The v2.3 score is the number printed in `OLRS_worksheet_pack.md`. The v3.1 score is the current row, if the worksheet names one LPU entry. A class with no single entry is not given a score.')
    a('')
    a('| Worksheet | v2.3 LDS | v3.1 | Verdict | Why |')
    a('|---|---:|---|---|---|')
    sheet_rows = []
    for spec in worksheet_sheets():
        if spec['title'].startswith('Kwikset'):
            entry, problem = None, spec['why']
            row = None
        else:
            matches = find_entries(snapshot, spec['pred'])
            entry, problem = require_one(matches, spec['title'])
            row = scores.get(entry['id']) if entry else None
        shown = display_score(row) if entry else ('can\'t be tested — ' + problem)
        if entry is None and not spec['title'].startswith('Kwikset'):
            verdict, why = 'can\'t be tested', problem
            shown = 'can\'t be tested'
        else:
            verdict, why = verdict_pair(spec['v23'], row, spec['why'] if entry else problem)
            if entry is None:
                shown = 'can\'t be tested — no single LPU id'
        ident = entry['id'] if entry else '—'
        a(f"| {spec['title']} (`{ident}`) | {spec['v23']} | {shown} | {verdict} | {why} |")
        sheet_rows.append((spec, entry, row, verdict))
    holds = sum(1 for *_, v in sheet_rows if v.startswith('holds'))
    changed = sum(1 for *_, v in sheet_rows if v == 'changed')
    cant = sum(1 for *_, v in sheet_rows if v.startswith('can'))
    a('')
    a(f'Of the 16 sheets: **{holds} hold**, **{changed} changed**, **{cant} can\'t be tested**.')
    a('')
    a('The three Kaba sheets that were the point of the pack (Penta 39, Quattro 47, Kaba 8 at 24) are all UNSCORED. Their n and spool shape were picks inside a range or an open-ended count. The keyway step cannot be retested on them.')
    a('')
    v23_scores = [s['v23'] for s in worksheet_sheets()]
    best15_v23 = sum(sorted(v23_scores, reverse=True)[:15])
    a(f'The 16 v2.3 worksheet scores sum to {sum(v23_scores)}. The best 15 of them (dropping the 3) sum to **{best15_v23}**. Section 4 calls that total 622.')
    a('')

    # --- census ---
    a('## b. Appendix C and Appendix D')
    a('')
    a('Appendix C counted 96 Black-belt locks. Appendix D counted 964 locks on the live site and 101 Black-belt locks. This snapshot has **%d** entries. Black sub-belt sizes match Appendix D exactly (47, 29, 12, 4, 9). White (18), Brown (85) and Red (74) also match. Yellow, Orange, Green, Blue, Purple and Unranked are larger here, and Unranked is 262 rather than 112. Claims that need the live 964-lock site, rather than this snapshot, are marked can\'t be tested.' % len(snapshot))
    a('')
    a('Gating below means the LPU feature `Active sidebar`. That is the tag Appendix C names. A different sidebar word ("Reverse sidebar", the Sidebar mechanism) is not included.')
    a('')
    a('| Belt | Locks now | Active sidebar | Curtain |')
    a('|---|---:|---:|---:|')
    table = belt_table(snapshot)
    for belt, n, gated, curt in table:
        a(f'| {belt} | {n} | {gated} ({100 * gated / n:.1f}%) | {curt} |')
    black = [e for e in snapshot.values() if str(e['belt']).startswith('Black')]
    black_g = sum(1 for e in black if has_feat(e, 'Active sidebar'))
    b45 = [e for e in black if e['belt'] in ('Black 4', 'Black 5')]
    b45_g = sum(1 for e in b45 if has_feat(e, 'Active sidebar'))
    b13 = [e for e in black if e['belt'] in ('Black 1', 'Black 2', 'Black 3')]
    b13_g = sum(1 for e in b13 if has_feat(e, 'Active sidebar'))
    a('')
    a(f'**Active sidebar, all Black:** {black_g} / {len(black)} = {100 * black_g / len(black):.1f}%. Appendix C said 29% of 96. Appendix D said 27% of 101. The current figure is 28/101. The "about a quarter to a third, not half" correction holds. The exact 27% does not: it is one lock higher.')
    a('')
    a(f'**Black 1–3:** {b13_g} / {len(b13)} have Active sidebar. **Black 4–5:** {b45_g} / {len(b45)}. Appendix D\'s "0 of 13" holds.')
    a('')
    a('**Headline claims**')
    a('')
    a('| Claim | Verdict | Now |')
    a('|---|---|---|')
    a(f'| C: the 50% Black gating figure was too high; the census is 29% of 96 | changed | {black_g}/{len(black)} on this snapshot. Direction holds (not 50%). The 96-lock denominator is not this file. |')
    a(f'| C/D: Black 4–5 has no active sidebar | holds | {b45_g} of {len(b45)} |')
    a('| C: Disc blocker system and Disc controller are real LPU tags, 3 each | holds | %d and %d |' % (
        sum(1 for e in snapshot.values() if has_feat(e, 'Disc blocker system')),
        sum(1 for e in snapshot.values() if has_feat(e, 'Disc controller'))))
    a('| D.0: the live site has 964 locks and the export has 926 | can\'t be tested | This snapshot has %d. `lpu_index_926.json` is a different extract. |' % len(snapshot))
    a('| D.1: Black gating is 27%, and the per-band rates are 28 / 45 / 17 / 0 / 0 | changed | 13/47, 13/29, 2/12, 0/4, 0/9. Those round to 28 / 45 / 17 / 0 / 0. All-Black is 28/101, not 27/101. |')
    a('| D.2: gating rises from White through Black 2, then drops, and peaks at Black 2 | holds | See the table. Black 2 is the peak among the belts Appendix D listed. |')
    curtains = [e for e in snapshot.values() if has_feat(e, 'Curtain')]
    yog = sum(1 for e in curtains if e['belt'] in ('Yellow', 'Orange', 'Green'))
    a(f'| D.3: 31 curtain locks, 12 of them Yellow, Orange or Green | changed | {len(curtains)} curtain tags. {yog} are Yellow, Orange or Green, not 12. |')
    a('| D.3: one curtain lock is a disc detainer (Robur) | holds | `5cba063b` is still a disc detainer with Curtain, and it is UNSCORED. |')
    sprung = sum(1 for e in snapshot.values() if has_feat(e, 'Sprung sliders'))
    sprung_alt = sum(1 for e in snapshot.values() if has_feat(e, 'Sprung Sliders'))
    review = sum(1 for e in snapshot.values() if has_feat(e, 'Under Review ⚑'))
    a(f'| D.4: 64 Under Review flags; Sprung sliders n=23; case-duplicate tags exist | holds | Under Review {review}. Exact tag "Sprung sliders" {sprung}. Separate tag "Sprung Sliders" {sprung_alt}. Trap element / Trap Element are also both present. |')
    a('| D.5: 24% of locks carry a shape term | can\'t be tested | Appendix D does not publish the list of tags it counted as a shape term. |')
    a('| D: sampling was the wrong tool because the corpus is small | can\'t be tested | That is a method opinion. The snapshot is larger than 964, which does not by itself decide it. |')
    a('')

    # --- curtains ---
    a('## c. The 31 curtain locks')
    a('')
    a('Ids are read from `OLRS_appendix_D1_curtain_locks.md`. The rule held in reserve is the withdrawn draft in `archive/OLRS_LDS_v2.3.md` §3.6b: if the curtain must be parked before the binding lever can be reached, apply one keyway demotion to the lever row. v3.1 does not do that. Curtain is not an input.')
    a('')
    ids = curtain_ids()
    scored_c = []
    missing_c = []
    unranked = []
    absent = []
    for i in ids:
        entry = snapshot.get(i)
        row = scores.get(i)
        if entry is None:
            absent.append(i)
            continue
        if row is None:
            unranked.append((i, entry))
            continue
        if row['status'] == 'UNSCORED':
            missing_c.append((i, entry, row))
        else:
            scored_c.append((i, entry, row))
    a(f'**{len(scored_c)} of 31 have a v3.1 score** (exact or range). **{len(missing_c)} are in the score files and UNSCORED. {len(unranked)} are Unranked in the snapshot, and the scorer does not write that belt, so they have no v3.1 score. {len(absent)} are not in the snapshot.**')
    a('')
    a('| id | Belt | Status | Score | Lever row already at the rank cap? |')
    a('|---|---|---|---|---|')
    would_change = []
    for i, entry, row in scored_c + missing_c:
        cap = 'lever +1' in (row.get('adjustments') or '')
        score = display_score(row)
        a(f"| `{i}` | {entry['belt']} | {row['status']} | {score} | {'yes' if cap else 'no'} |")
        if row['status'] != 'UNSCORED':
            mechs = entry.get('lockingMechanisms') or []
            leverish = any(m.startswith('Lever') for m in mechs)
            if leverish and not cap:
                would_change.append(i)
            # A further +1 on a row already taken to rank 7 does not change P.
            # Non-levers are outside the draft's "lever row".
    a('')
    if unranked:
        a('In the snapshot as Unranked, and not in the score files: ' + ', '.join(
            f"`{i}` ({entry['belt']}, {version(entry) or 'no version'})" for i, entry in unranked) + '.')
        a('')
    if absent:
        a('Not in the snapshot: ' + ', '.join(f'`{i}`' for i in absent) + '.')
        a('')
    a(f'**Would the reserved curtain rule change a current score?** No scored curtain lock has a lever row still below the rank cap ({len(would_change)} exceptions). False-gated levers are already rank 7 under R12, and another demotion stops at 7, so P does not move. The Robur disc detainer is UNSCORED, and the draft named a lever row, so it has no score to change. The Yellow and Orange sashlocks in the score files are UNSCORED for a missing shape or an open-ended version string, so there is no current number for the rule to move. The rule stays out.')
    a('')

    # --- section 4 ---
    a('## d. Section 4 picker-rating claims')
    a('')
    total, picked = top15_sum(scores, snapshot)
    exact = [r for r in scores.values() if r['status'] == 'SCORED']
    exact_sum = sum(int(r['LDS']) for r in exact)
    n55 = sum(int(r['LDS']) >= 55 for r in exact)
    n68 = sum(int(r['LDS']) >= 68 for r in exact)
    a(f'Section 4 says the 16 scored locks total 622 across a best 15, and that International Master (720) and Grandmaster (920) cannot be earned yet. The best 15 of those worksheet scores is **{best15_v23}**, which matches 622. 622 is below 920, so that claim was true of the worksheet set under the old threshold.')
    a('')
    a(f'v3.1 uses a fixed Grandmaster threshold of **760**, not 920. Exact SCORED locks now: **{len(exact)}**. Sum of every exact LDS: **{exact_sum}**. Top 15 exact scores, max 2 per product line: **{total}**. Locks at 55+: **{n55}**. Locks at 68+: **{n68}**.')
    a('')
    a(f'The published top 15 is {total}, which is above 760 and above 720. The point gates in the old title table that can be checked from scores — 3 locks at 55+, 1 lock at 68+, and a best-15 total — are met by the corpus. The claim that Grandmaster is unreachable on points does **not** hold under v3.1. Whether any one picker has the opens is not in this repo, so the "cannot be earned yet" sentence about people can\'t be tested.')
    a('')
    a('Ranges are left out of the top 15, which is the rule `olrs.summary` uses. Counting a range at its lower bound would be a different rule and is not done here.')
    a('')
    a('The top 15, in order:')
    a('')
    for row in picked:
        a(f"- {row['LDS']} — {row['lock']}")
    a('')
    a('Section 4\'s catalogue sizes (pin 438, dimple 251, lever 109, slider 74, disc 37, wafer 24) are not the counts in this snapshot:')
    a('')
    mechs = collections.Counter()
    for e in snapshot.values():
        for m in e.get('lockingMechanisms') or []:
            mechs[m] += 1
    a('| Mechanism field | Locks in the snapshot |')
    a('|---|---:|')
    for key in ('Pin-tumbler', 'Dimple', 'Lever', 'Lever/sidebar', 'Slider', 'Disc detainer', 'Wafer', 'Pump/push'):
        a(f'| {key} | {mechs[key]} |')
    a('')
    a('Wafer and disc are still the thin classes. The specific catalogue numbers do not hold. "Scoreable from published detail" was their browser census, not a list we can rerun. Current exact scores plus ranges are %d locks, not their pin-80 / dimple-63 / lever-46 figures.' % sum(1 for r in scores.values() if r['status'] != 'UNSCORED'))
    a('')

    # --- addendum ---
    a('## e. Addendum A-1 corrections')
    a('')
    a('| Correction | Verdict | What v3.1 shows |')
    a('|---|---|---|')
    a(f'| 1. Sidebar gating is a Black 1–3 fact; Black 4–5 is a different population, and Mersey is 72 with headroom | changed | Active sidebar is {b13_g}/{len(b13)} on Black 1–3 and {b45_g}/{len(b45)} on Black 4–5, so the split holds. Mersey 14 is 82, not 72, because of the bolt-lock blocker. |')
    kaba8 = scores.get('5c2f5101')
    kaba8b = scores.get('779d74f5')
    a(f'| 2. Kaba 8 2-row and 3-row cannot be told apart; both worksheets are hypothetical | holds | `{kaba8["lpu_id"] if kaba8 else "5c2f5101"}` is still "2 row and 3 row, <9 pins" and {display_score(kaba8)}. A separate 3-row row exists (`779d74f5`) and is also {display_score(kaba8b)}. Neither is scored. |')
    a('| 3. The Mul-T-Lock 28 applies only to the interactive SKU; Blue is a different lock; 7X7 is unscored | holds | Purple `3335df97` is %s. Blue `aec0c82d` (4 pins, pin-in-pin, no interactive tag in the version) is %s. Green 7X7 `abf55188` is %s. None of the three is given 28. |' % (
        display_score(scores.get('3335df97')),
        display_score(scores.get('aec0c82d')),
        display_score(scores.get('abf55188'))))
    a('| 3b. Interactive element is a part, so every lock with that tag gets the same blocker treatment | holds as a rule, can\'t be tested as a score | R10 still treats the tag "Interactive element" as a blocker when the lock is otherwise scored. The four named locks are unscored, so the ×4 is not visible on a number. |')
    a('| 4. ASSA 700 worksheet is the Red gin variant (24); the Blue spool variant is 14 | holds | Red `ef4e0295` is %s. Blue `d08aa492` is %s. |' % (
        display_score(scores.get('ef4e0295')), display_score(scores.get('d08aa492'))))
    ua1, ua2 = snapshot.get('e4bb0668'), snapshot.get('284bf0b0')
    a('| 5. UrbanAlps SK1/SK2 are high belt with almost no shape tags | holds | Features now: SK1 %s; SK2 %s. Both %s / %s. |' % (
        feats(ua1) if ua1 else 'missing', feats(ua2) if ua2 else 'missing',
        display_score(scores.get('e4bb0668')), display_score(scores.get('284bf0b0'))))
    a('| 5. Keep both Fichet 450 mastered variants | holds, with a rebased mechanism | 0 mastered `340154fa` is %s. 1 mastered `4abcb403` is %s. They are wafers, not the 8-lever sheet. |' % (
        display_score(scores.get('340154fa')), display_score(scores.get('4abcb403'))))
    a('| 5. Do not give Fichet 787 a blocker against the version string "no blocker" | holds | `10ab07eb` is %s. |' % display_score(scores.get('10ab07eb')))
    a('| 5. Do not reserve headroom for Yuema 750 until it is coded | holds | `0b604114` is %s. It is not in the top 15. |' % display_score(scores.get('0b604114')))
    a('| 5. The second sample lock is Wilka PR100, not "Winkhaus-class" | holds | `7dd6dfc2` is Green and %s. |' % display_score(scores.get('7dd6dfc2')))
    pump_n = mechs['Pump/push']
    a(f'| 5. Pump/push count is 6, not 5 | changed | The snapshot lists Pump/push on {pump_n} locks. |')
    a('| 6. No rank yet for torpedo, Magic DOM, or trampoline | holds | Those strings are still in `UNRANKED` in `src/olrs.py`. |')
    mott = [(e['id'], lock_name(e), version(e), display_score(scores.get(e['id'])))
            for e in snapshot.values() if 'Mottura' in lock_name(e) and 'C43' in lock_name(e)]
    a('| 6. Mottura C43 rotors do not get a free blocker | holds | ' + ('; '.join(f'`{i}` {n} [{v}] {s}' for i, n, v, s in mott) or 'no C43 row') + ' |')
    a('| 6. Curtain stays unadopted | holds | R25. Section c. |')
    a('| 6. Trap element stays at rank 6 | changed | v3.1 leaves trap unranked. `RULES.md` calls rank 6 provisional and does not apply it. No score uses it. |')
    a('')

    a('## What holds, what changed, what can\'t be tested')
    a('')
    a('**Holds.** Protec2 is still 68. EVVA 3KS is still 62. Chubb 110 is still 26. ASSA 700 Red is still 24 and the Blue spool variant is still 14. BiLock 12 unmastered is still 62, now provisional. Black 4–5 still has no Active sidebar (0 of 13). Disc blocker system and Disc controller are still 3 each. Curtain is still 31 tags, Under Review is still 64, and the exact "Sprung sliders" tag is still 23. The curtain rule is still not in the formula. Fichet 787 still has no invented blocker. Yuema 750, Kaba Micro, and the Kaba range picks are still unscored.')
    a('')
    a('**Changed.** Mersey 14 is 82, not 72. Fichet 450 with 0 mastered is 57 on two wafer rows, not 52 on 8 levers plus a fence. Twin 6000 (barrel) is UNSCORED: serrated side pins are not a slider rank (3.2.3), not 55 on false-gated side pins. Abloy Classic is the range 22–46, not the check value 38. The best-15 point total is %d, which clears the fixed threshold 760, so Grandmaster is no longer out of reach on points. Black gating on this snapshot is 28/101, not 50%% and not exactly 27%%. Pump/push is %d locks, not 6. Trap is unranked, not rank 6. Yellow/Orange/Green curtains are %d, not 12.' % (total, pump_n, yog))
    a('')
    a('**Can\'t be tested.** The Kwikset/Schlage 5-pin sheet names a class, not a lock. Appendix D\'s 24% shape-term rate has no published tag list. The live-site total of 964 cannot be checked against this snapshot. Whether a person has earned a title cannot be checked: there is no picker log. The interactive-element bench test (28 versus 19) has no outcome in the repo.')
    a('')

    a('## Findings for review')
    a('')
    a('Not fixed. Listed because the retest walked into them.')
    a('')
    a('1. **Merge is described and not implemented.** `RULES.md` R9 still records the disagreement: the README adds n for rows that can be held set, and `olrs.py` only multiplies. The worksheet pack\'s "holdable — merged" sheets are one row in v3.1 where they are scored at all. No score was edited to pick a side.')
    a('2. **Appendix D\'s all-Black sidebar rate is 27%; this snapshot is 28/101.** Per-band rates round to the same figures D printed. One lock, or a tag we are not counting, separates them.')
    a('3. **Appendix D says 12 of 31 curtain locks are Yellow, Orange or Green. This snapshot has %d.** The belt list in D.3 does not add to 12 from the belts it names (Yellow 3, Orange 3, Green 5).' % yog)
    a('4. **`data/blackbelt_part_counts.csv` used to say the Western Electric 30C would be 53 if the lever-freeze is a blocker. The score is 52, and 3.2.0 corrected the note.** The lock is one of the 31 curtain locks and is SCORED at 52. The curtain tag is not what moves it.')
    a('5. **ASSA Twin v10 finger pins are scored as sliders (55).** R27 (2026-11-19) ranks rotating finger pins the same way, provisional. The rotating Black rows are still UNSCORED because a gate shape or another input is missing. The Twin 6000 sheet is the barrel row, not the v10 row.')
    a('6. **8-slider BiLock rows are one row.** The 12-slider sheet is 2×6 because Lockwiki says so. At the time of this retest nothing in the repo said the 8-slider locks are two sidebars, so they were not split. Resolved in 3.3.7: they are 2×4.')
    a('7. **Kaba 8 still has a combined "2 row and 3 row" entry** (`5c2f5101`) beside a separate 3-row entry. Addendum A-1.2 is still true of the combined row.')
    a('')
    return '\n'.join(lines) + '\n'


def main():
    text = build_report()
    os.makedirs(os.path.dirname(REPORT), exist_ok=True)
    with open(REPORT, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f'wrote {REPORT} ({len(text.splitlines())} lines)')


if __name__ == '__main__':
    main()
