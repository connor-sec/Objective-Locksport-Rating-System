"""The Yellow-belt audit report matches the score files."""
from pathlib import Path

import audit_yellow

ROOT = Path(__file__).resolve().parents[1]


def test_report_matches_the_script():
    generated = audit_yellow.build_report()
    committed = (ROOT / 'research' / 'audit_yellow.md').read_text(encoding='utf-8')
    assert generated == committed


def test_yellow_scores():
    scores, snap = audit_yellow.load()
    yellow = [e for e in snap.values() if e['belt'] == 'Yellow']
    assert len(yellow) == 72
    assert sum(1 for e in yellow if scores[e['id']]['status'] == 'SCORED') == 4
    assert sum(1 for e in yellow if scores[e['id']]['status'] == 'SCORED_RANGE') == 0
    geze = scores['6a51a8b7']
    assert geze['LDS'] == '3' and geze['bits'] == '3.69'
    assert geze['lpu_only'] == 'yes' and geze['provisional'] == 'no'
    assert geze['rows'] == '5 pin standard'
    defiant = scores['5f600c8e']
    assert defiant['LDS'] == '5' and defiant['lpu_only'] == 'yes'
    assert 'f_eff=0.9334' in defiant['rows']
    assert scores['c7d2eca1']['LDS'] == '2'
    assert scores['c2306424']['LDS'] == '10'
    assert scores['2455f0ae']['status'] == 'UNSCORED'
    assert scores['a0d1bf97']['status'] == 'UNSCORED'
    text = (ROOT / 'research' / 'audit_yellow.md').read_text(encoding='utf-8')
    assert '903, reached' in text
    assert 'not the page title' in text
    assert '20250728070025' in text
    assert '## Decisions made (2026-11-19, Connor)' in text
    assert 'None.' in text.split('## Decisions needed', 1)[1]
    assert '5 standard pins' in text
