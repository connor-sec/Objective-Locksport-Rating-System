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
    assert sum(1 for e in white if scores[e['id']]['status'] == 'SCORED') == 8
    assert sum(1 for e in white if scores[e['id']]['status'] == 'SCORED_RANGE') == 0
    five = scores['c800618f']
    assert five['LDS'] == '2' and five['lpu_only'] == 'no'
    for lid in ('5a91e6a5','38289b36','562e964e','dff62f52','f10deed6','79adf554','4bbeeb48'):
        row = scores[lid]
        assert row['LDS'] == '2' and row['bits'] == '3.37' and row['lpu_only'] == 'no'
        assert row['rows'] == '4 pin standard'
    assert 'W7 cylinder, not the W1' in scores['4bbeeb48']['sources']
    text = (ROOT / 'research' / 'audit_white.md').read_text(encoding='utf-8')
    assert '903, reached' in text
    assert 'not the page title' in text
    assert '20260928200648' in text
    assert '## Decisions made (2026-11-19, Connor)' in text
    assert 'None.' in text.split('## Decisions needed', 1)[1]
    assert '| All | 876 | 72 | 12 | 792 |' in text
