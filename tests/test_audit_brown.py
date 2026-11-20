"""The Brown-belt audit report matches the score files."""
from pathlib import Path

import audit_brown

ROOT = Path(__file__).resolve().parents[1]


def test_report_matches_the_script():
    generated = audit_brown.build_report()
    committed = (ROOT / 'research' / 'audit_brown.md').read_text(encoding='utf-8')
    assert generated == committed


def test_brown_scores():
    scores, snap = audit_brown.load()
    brown = [e for e in snap.values() if e['belt'] == 'Brown']
    assert len(brown) == 85
    desmo = scores['1459e2c6']
    gerda = scores['594b1a1c']
    assert desmo['LDS'] == '45'
    assert desmo['lpu_only'] == 'no'
    assert desmo['provisional'] == 'no'
    assert gerda['LDS'] == '38'
    assert gerda['lpu_only'] == 'no'
    text = (ROOT / 'research' / 'audit_brown.md').read_text(encoding='utf-8')
    assert '903, reached' in text
    assert '## Decisions made (2026-11-19, Connor)' in text
    assert '## Decisions needed' in text
    assert scores['b9b7ba7c']['status'] == 'UNSCORED'
    assert scores['8625f848']['status'] == 'UNSCORED'
    assert scores['b8350900']['status'] == 'UNSCORED'
    assert scores['c9d6d06d']['status'] == 'UNSCORED'
    assert scores['93c49314']['status'] == 'UNSCORED'
    assert 'Kept as levers' in scores['58cbc037']['missing_input']
    assert 'None.' in text.split('## Decisions needed', 1)[1]
