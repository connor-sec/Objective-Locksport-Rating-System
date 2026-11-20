#!/usr/bin/env python3
"""Blue-belt audit table for v3.2. Does not score a lock from a guess.

    python3 src/audit_blue.py
"""
import csv
import json
import os
import collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPORT = os.path.join(ROOT, 'research', 'audit_blue.md')

FOUND = {
    'ea0efaca': 'UNSCORED. Split. Bravus.1000 catalogue: 6 spring-loaded locking elements. Trap element is not a rank. 2000 and 3000 are separate rows.',
    'f96de7cc': 'UNSCORED. ABUS D10PS: 10 locking elements in 2 rows, and anti-picking pins. Anti-picking pins stay unranked.',
    '779e7dcb': 'UNSCORED. Yale 500 series: 5 pins and anti-pick. Not copied onto Yale B. Anti-picking pins stay unranked.',
    '18f3c21f': 'UNSCORED. EPS counts conflict (5 or 6, Lockwiki six, EPS-5 says 5). Mushroom is rank 3 (R28). The count still conflicts, and the trap element is not a rank.',
    'da54208c': 'UNSCORED. Lockwiki: DPS is five pin-tumblers and a sidebar. Trap element is not a rank. The five is not scored.',
    'eec4bd4a': 'UNSCORED. DOM ix 5KG: 5 active elements and 4 anti-picking elements. A gut names torpedo pins. Neither is a rank.',
    '7786832f': 'UNSCORED. Fontaine: "5 ou 7 paillettes" and "7 barrettes." Neither count is picked. No false-gate source.',
    '331c9d36': 'UNSCORED. 356S63, 214A40, 215A40, and 270S70 still have no count. The 334 series is 331c9d36-334.',
    'aa7fc00e': 'UNSCORED. Version is 5 pin. Overmilling and "special tumbler pins" are not a rank. The 6- and 7-pin cylinders are not this row.',
    'f9aceec0': 'UNSCORED. CISA C3000: 6-pin key bitting and variable-shape drivers. Variable shape is not a rank.',
    '7128b1da': 'UNSCORED. ISEO F6: 6 pins and 2 picking-resistant counterpins. Picking-resistant pins stay unranked.',
    '6e0bfdd2': 'UNSCORED. Integrator: 7 chambers. The plug pin is not a ranked shape, and the dimple row count is not stated.',
    '2c9d12fc': 'UNSCORED. N-tra: 6 solid pin tumblers and up to 8 radial pins. "Up to" is open. "Solid" is not a stated standard pin.',
    'a2a10bc7': 'UNSCORED. Dealers confirm 5 levers. No false-gate source. Invincible false notching is not copied.',
    'c8c0ee06': 'UNSCORED. A written description of a Kryptonite Evolution says five discs. That model is not this row.',
    '69d4ef86': 'UNSCORED. An M3 BiLevel cutaway says 6 pins, rotation, and a sidebar. Rotating pins are not a rank. Not copied here.',
    '74c225d1': 'UNSCORED -> 14. Connor (2026-11-19) identifies this row as the PL410-PRO. 7 spool pins, same source and rank as the 90A-PRO. Not provisional. lpu_only no.',
    'ab9df828': 'UNSCORED. A written description of a Magmaus SDL50 says 10 discs. Not copied onto Kawaha or this combined row.',
    '9d337b72': 'UNSCORED. Version is 6 lever. No false-gate source for the 2m22.',
    '85d93eb1': 'No change. 13, lpu_only no. 5 pin, worst stated driver is the T-pin.',
    'fb5a9eb7': 'No change. 14, lpu_only no. 7 pin spool, from the v2.2 catalogue.',
    'd9e3829f': 'No change. 17, lpu_only yes. 5 pin barrel and matched countermilling are the LPU version.',
    'd08aa492': 'No change. 14, lpu_only yes. 7 pin spools are the LPU version.',
    '32c85438': 'No change. 26, lpu_only yes. 5 levers and false gates are the LPU version.',
    '0c946064': 'No change. 26, lpu_only yes. 5 levers and false gates are the LPU version.',
    '5b842c0e': 'No change. 26, lpu_only yes. 5 levers and false gates are the LPU version.',
    '0f7eb0f2': 'No change. 31, lpu_only yes. 6 levers and false gates are the LPU version.',
    'e2d201c9': 'No change. 26, lpu_only yes. 5 levers and false gates are the LPU version.',
    '86703028': 'No change. 26, lpu_only yes. Catalogue says anti-pick, which is not a false gate. False gates stay the LPU feature.',
}


def load():
    scores = {}
    for name in ('olrs_scores.csv', 'olrs_scores_other_belts.csv'):
        with open(os.path.join(ROOT, 'data', name), newline='', encoding='utf-8') as f:
            for row in csv.DictReader(f):
                scores[row['lpu_id']] = row
    snap = {x['id']: x for x in json.load(open(os.path.join(ROOT, 'data', 'lpu_snapshot.json'), encoding='utf-8'))}
    return scores, snap


def name_of(entry):
    return ' / '.join((m.get('make', '') + ' ' + m.get('model', '')).strip() for m in entry['makeModels'])


def show(row):
    if row['status'] == 'UNSCORED':
        return 'UNSCORED'
    if row['status'] == 'SCORED_RANGE':
        return f"{row['LDS_low']}–{row['LDS_high']}"
    return row['LDS']


def blue_rows(scores, snap):
    rows = []
    for e in snap.values():
        if e['belt'] != 'Blue':
            continue
        rows.append((e['id'], scores[e['id']], name_of(e)))
    rows.sort(key=lambda t: t[2].lower())
    return rows


def build_report():
    scores, snap = load()
    blue = blue_rows(scores, snap)
    if len(blue) != 144:
        raise SystemExit(f'expected 144 Blue locks, found {len(blue)}')
    lines = []
    a = lines.append
    a('# Blue-belt audit (v3.2)')
    a('')
    a('Generated by `python3 src/audit_blue.py`. Belts other than Blue are not in this pass. No input was estimated. A lock stays UNSCORED when a published source does not state the missing input. Video titles and file names are not sources. "Usually," "typically," and "I believe" are not exact.')
    a('')
    a('Reproduction: `python3 src/olrs.py --verify` checks the ledger. Rules used are v3.2.0 plus the 2026-11-19 decisions: R16, R25, R26, R27, sprung sliders provisional, blockers ×4, serrations are not a slider or lever rank, anti-picking pins unranked.')
    a('')
    counts = collections.Counter(row['status'] for _, row, _ in blue)
    lpu_yes = sum(1 for _, row, _ in blue if row.get('lpu_only') == 'yes' and row['status'] != 'UNSCORED')
    a('## Summary')
    a('')
    a('| | Before this pass | After |')
    a('|---|---:|---:|')
    a(f"| SCORED | 10 | {counts['SCORED']} |")
    a(f"| SCORED_RANGE | 0 | {counts['SCORED_RANGE']} |")
    a(f"| UNSCORED | 134 | {counts['UNSCORED']} |")
    a(f"| lpu_only on a scored or ranged row | 8 | {lpu_yes} |")
    a('| Newly scored | — | 1 |')
    a('| Score that moved | — | none |')
    a('| Top 15 / threshold 760 | 903, reached | unchanged |')
    a('')
    a('The top 15 is the Black and Red exact scores only. PACLOCK PL410 (`74c225d1`) goes UNSCORED → 14. No earlier LDS moved, and 14 does not enter the top 15. Three extra UNSCORED rows are not in the 144: `ea0efaca-2000` (Bravus.2000), `ea0efaca-3000` (Bravus.3000), and `331c9d36-334` (Lockwood 334 series).')
    a('')
    a('## Per lock')
    a('')
    a('| id | Name | Score | lpu_only | What this pass did |')
    a('|---|---|---|---|---|')
    for lid, row, name in blue:
        note = FOUND.get(lid)
        if note:
            change = note
        elif row['status'] == 'UNSCORED':
            change = 'No published count or shape that the rules can score. Missing: ' + row['missing_input']
        else:
            flag = ' provisional' if row.get('provisional') == 'yes' else ''
            change = f"No change. {row['status']}{flag}."
        a(f"| `{lid}` | {name} | {show(row)} | {row.get('lpu_only') or ''} | {change.replace('|', '/')} |")
    a('')
    a('## Splits')
    a('')
    a('`ea0efaca` is Bravus.1000 only. The catalogue gives Bravus.2000 "10 spring-loaded locking elements in two rows" and Bravus.3000 "10 spring-loaded locking elements and up to 6 coded pins." All three stay UNSCORED because the LPU row tags a trap element.')
    a('')
    a('`331c9d36-334` records the Lockwood 334 series. Lockwiki says 5 pins, repinnable to 6, shallow spools except one standard pin. A picker write-up of one 334B45 says five spool drivers and no standard driver. Neither shape is picked. The other models on `331c9d36` do not get the 5.')
    a('')
    a('## Decisions made (2026-11-19, Connor)')
    a('')
    a('Applied in 3.2.7. Items 1–9 accept the audit recommendations. Item 10 overrides the recommendation and scores the PL410.')
    a('')
    a('1. **Lockwood 334 stays UNSCORED.** `331c9d36-334` keeps both accounts: Lockwiki (shallow spools except one standard pin) and a picker write-up (five spool drivers). Neither is picked. The 5 is not copied onto `331c9d36`.')
    a('2. **Yale 500\'s 5 is not copied onto Yale B.** `779e7dcb` stays UNSCORED. Anti-picking pins stay unranked.')
    a('3. **EVVA EPS. No count picked.** 5 or 6, Lockwiki\'s six, and the EPS-5 page\'s 5 all stay on the row. `18f3c21f` stays UNSCORED. Mushroom is rank 3 (R28). The trap element is not a rank.')
    a('4. **Fontaine. Conflict recorded.** "5 ou 7 paillettes" and "7 barrettes" stay on `7786832f`. No count is picked. It stays UNSCORED.')
    a('5. **No invented Sidebar s.** BKS Detect 3, Medeco Biaxial, Medeco Original Camlock, and Yale 2100 stay UNSCORED.')
    a('6. **Overmilling is not a rank.** Gege pExtra (`aa7fc00e`) stays the 5-pin version and stays UNSCORED. The brochure\'s 6- and 7-pin cylinders are not this row.')
    a('7. **Integrator cuts are not pin-in-pin.** `6e0bfdd2` stays UNSCORED. The shape is not ranked and the dimple row count is not stated.')
    a('8. **Kryptonite and Magmaus counts are not copied.** The Evolution write-up (five discs) and the Magmaus SDL50 write-up (10 discs) are not applied to `c8c0ee06` or `ab9df828`.')
    a('9. **"Solid" and "variable shape" are not ranks.** N-tra (`2c9d12fc`) and CISA C3000 (`f9aceec0`) stay UNSCORED. "Up to 8" stays open.')
    a('10. **PACLOCK PL410 is the PL410-PRO.** `74c225d1` is scored as 7 spool pins, the same source and rank as the 90A-PRO (`fb5a9eb7`). LDS 14. Not provisional. `lpu_only` no. The PACLOCK catalog lists both as 7-pin "PRO" technology.')
    a('')
    a('## Deferred')
    a('')
    a('The mixed-pin-row rule is left for later. `331c9d36-334` stays UNSCORED until a rule says which rank a row uses when one source says spools except one standard pin and another says five spools.')
    a('')
    a('## Decisions needed')
    a('')
    a('None.')
    a('')
    return '\n'.join(lines) + '\n'


def main():
    text = build_report()
    with open(REPORT, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f'wrote {REPORT}')


if __name__ == '__main__':
    main()
