"""The Orange-belt audit report matches the score files."""
from pathlib import Path

import audit_orange

ROOT = Path(__file__).resolve().parents[1]


def test_report_matches_the_script():
    generated = audit_orange.build_report()
    committed = (ROOT / 'research' / 'audit_orange.md').read_text(encoding='utf-8')
    assert generated == committed


def test_orange_scores():
    scores, snap = audit_orange.load()
    orange = [e for e in snap.values() if e['belt'] == 'Orange']
    assert len(orange) == 84
    assert sum(1 for e in orange if scores[e['id']]['status'] == 'SCORED') == 4
    easi = scores['26315d0f']
    assert easi['LDS'] == '26' and easi['lpu_only'] == 'yes' and easi['provisional'] == 'no'
    assert scores['59dab099']['LDS'] == '7'
    assert scores['59dab099']['lpu_only'] == 'yes'
    assert scores['5f600c8e']['LDS'] == '5'
    text = (ROOT / 'research' / 'audit_orange.md').read_text(encoding='utf-8')
    assert '903, reached' in text
    assert '## Quote check' in text
    assert 'not taken from the page title' in text
    assert '## Decisions made (2026-11-19, Connor)' in text
    assert 'None.' in text.split('## Decisions needed', 1)[1]
    assert scores['9982c0eb']['status'] == 'UNSCORED'
    assert '9-pins, mushroom drivers' in scores['9982c0eb']['missing_input']
    assert 'per-type counts are not stated' in scores['05298f91']['missing_input']
