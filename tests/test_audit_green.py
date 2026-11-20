"""The Green-belt audit report matches the score files."""
from pathlib import Path

import audit_green

ROOT = Path(__file__).resolve().parents[1]


def test_report_matches_the_script():
    generated = audit_green.build_report()
    committed = (ROOT / 'research' / 'audit_green.md').read_text(encoding='utf-8')
    assert generated == committed


def test_green_scores():
    scores, snap = audit_green.load()
    green = [e for e in snap.values() if e['belt'] == 'Green']
    assert len(green) == 160
    assert sum(1 for e in green if scores[e['id']]['status'] == 'SCORED') == 7
    assert sum(1 for e in green if scores[e['id']]['status'] == 'SCORED_RANGE') == 1
    m410 = scores['c942490e']
    assert m410['LDS'] == '11' and m410['bits'] == '5.22'
    assert m410['lpu_only'] == 'no' and m410['provisional'] == 'no'
    assert 'f_eff=0.6947' in m410['rows']
    assert scores['2ae1e0b8']['LDS'] == '8'
    assert 'serrated and serrated-spool drivers' in scores['2ae1e0b8']['sources']
    assert scores['8ad36e8a']['LDS'] == '12'
    m6835 = scores['366d5f50']
    s6835 = scores['366d5f50-s6835']
    assert m6835['LDS'] == '10' and m6835['bits'] == '4.93' and m6835['lpu_only'] == 'no'
    assert s6835['LDS'] == '12' and s6835['bits'] == '5.35' and s6835['lpu_only'] == 'no'
    assert 'W6000/5 pin' in m6835['sources'] and 'W401/6 pin' in s6835['sources']
    assert scores['74a00ae3']['status'] == 'UNSCORED'
    assert scores['74a00ae3-34cs']['status'] == 'UNSCORED'
    assert scores['2bf16de8']['status'] == 'UNSCORED'
    text = (ROOT / 'research' / 'audit_green.md').read_text(encoding='utf-8')
    assert '903, reached' in text
    assert 'not taken from the page title' in text
    assert '20240818215906' in text
    assert '## Decisions made (2026-11-19, Connor)' in text
    assert 'None.' in text.split('## Decisions needed', 1)[1]
    assert '5 spools and 1 lightly serrated pin' in text
