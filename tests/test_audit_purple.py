"""The Purple-belt audit report matches the score files."""
from pathlib import Path

import audit_purple

ROOT = Path(__file__).resolve().parents[1]


def test_report_matches_the_script():
    generated = audit_purple.build_report()
    committed = (ROOT / 'research' / 'audit_purple.md').read_text(encoding='utf-8')
    assert generated == committed


def test_purple_scores():
    scores, snap = audit_purple.load()
    purple = [e for e in snap.values() if e['belt'] == 'Purple']
    assert len(purple) == 124
    assert sum(1 for e in purple if scores[e['id']]['status'] == 'SCORED') == 8
    assert sum(1 for e in purple if scores[e['id']]['status'] == 'SCORED_RANGE') == 2
    desmo = scores['039a239f']
    assa = scores['45e3cde7']
    we = scores['5958a65b']
    assert desmo['LDS'] == '36' and desmo['lpu_only'] == 'no' and desmo['provisional'] == 'no'
    assert assa['LDS'] == '21' and assa['lpu_only'] == 'no'
    assert we['LDS'] == '26' and we['lpu_only'] == 'yes' and we['provisional'] == 'no'
    assert scores['5958a65b-29a']['status'] == 'UNSCORED'
    assert scores['45e3cde7-other']['status'] == 'UNSCORED'
    text = (ROOT / 'research' / 'audit_purple.md').read_text(encoding='utf-8')
    assert '903, reached' in text
    assert '## Decisions needed' in text
    assert 'Mixed-pin rows | — | 0 |' in text
