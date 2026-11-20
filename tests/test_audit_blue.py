"""The Blue-belt audit report matches the score files."""
from pathlib import Path

import audit_blue

ROOT = Path(__file__).resolve().parents[1]


def test_report_matches_the_script():
    generated = audit_blue.build_report()
    committed = (ROOT / 'research' / 'audit_blue.md').read_text(encoding='utf-8')
    assert generated == committed


def test_blue_scores():
    scores, snap = audit_blue.load()
    blue = [e for e in snap.values() if e['belt'] == 'Blue']
    assert len(blue) == 144
    statuses = {scores[e['id']]['status'] for e in blue}
    assert statuses <= {'SCORED', 'UNSCORED'}
    assert sum(1 for e in blue if scores[e['id']]['status'] == 'SCORED') == 11
    pl410 = scores['74c225d1']
    assert pl410['LDS'] == '14'
    assert pl410['lpu_only'] == 'no'
    assert pl410['provisional'] == 'no'
    assert scores['331c9d36-334']['status'] == 'UNSCORED'
    assert scores['ea0efaca-2000']['status'] == 'UNSCORED'
    assert scores['ea0efaca-3000']['status'] == 'UNSCORED'
    assert scores['eec4bd4a']['blocker'] == 'y'
    text = (ROOT / 'research' / 'audit_blue.md').read_text(encoding='utf-8')
    assert '903, reached' in text
    assert '## Decisions made (2026-11-19, Connor)' in text
    assert 'R29 does not score' in text
    assert '## Decisions needed' in text
    assert 'None.' in text.split('## Decisions needed', 1)[1]
