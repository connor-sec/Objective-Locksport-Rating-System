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
    assert sum(1 for e in purple if scores[e['id']]['status'] == 'SCORED') == 7
    assert sum(1 for e in purple if scores[e['id']]['status'] == 'SCORED_RANGE') == 2
    desmo = scores['039a239f']
    assa = scores['45e3cde7']
    we = scores['5958a65b']
    assert desmo['LDS'] == '36' and desmo['lpu_only'] == 'no' and desmo['provisional'] == 'no'
    assert assa['status'] == 'UNSCORED' and assa['LDS'] == ''
    assert 'n=6 is sourced' in assa['missing_input']
    assert we['LDS'] == '26' and we['lpu_only'] == 'yes' and we['provisional'] == 'no'
    for lid in ('5958a65b-29a','45e3cde7-other','41f9efa2-gen1','41f9efa2-gen2','06ddb074-gen4','06ddb074-gen5'):
        assert scores[lid]['status'] == 'UNSCORED'
    text = (ROOT / 'research' / 'audit_purple.md').read_text(encoding='utf-8')
    assert '903, reached' in text
    assert '## Decisions made (2026-11-19, Connor)' in text
    assert 'None.' in text.split('## Decisions needed', 1)[1]
    assert 'not a post title' in text
