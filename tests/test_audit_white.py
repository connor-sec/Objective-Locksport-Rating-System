"""The White-belt audit report matches the score files."""
from pathlib import Path

import audit_white

ROOT = Path(__file__).resolve().parents[1]


def test_report_matches_the_script():
    generated = audit_white.build_report()
    committed = (ROOT / 'research' / 'audit_white.md').read_text(encoding='utf-8')
    assert generated == committed


def test_white_scores():
    scores, snap = audit_white.load()
    white = [e for e in snap.values() if e['belt'] == 'White']
    assert len(white) == 18
    assert sum(1 for e in white if scores[e['id']]['status'] == 'SCORED') == 1
    assert sum(1 for e in white if scores[e['id']]['status'] == 'SCORED_RANGE') == 0
    five = scores['c800618f']
    assert five['LDS'] == '2' and five['lpu_only'] == 'no'
    assert scores['562e964e']['status'] == 'UNSCORED'
    assert '4-pin W1' in scores['562e964e']['missing_input']
    assert '4-pin W7' in scores['4bbeeb48']['missing_input']
    text = (ROOT / 'research' / 'audit_white.md').read_text(encoding='utf-8')
    assert '903, reached' in text
    assert 'not in the page title' in text
    assert '20241111173841' in text
    assert '| All | 876 | 65 | 12 | 799 |' in text
    assert '## Decisions needed' in text
