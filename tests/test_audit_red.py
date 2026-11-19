"""The Red-belt audit report matches the score files."""
import json
from pathlib import Path

import audit_red

ROOT = Path(__file__).resolve().parents[1]


def test_report_matches_the_script():
    generated = audit_red.build_report()
    committed = (ROOT / 'research' / 'audit_red.md').read_text(encoding='utf-8')
    assert generated == committed


def test_red_counts_and_the_new_score():
    scores, snap = audit_red.load()
    red = [e for e in snap.values() if e['belt'] == 'Red']
    assert len(red) == 74
    assert scores['814c5368']['LDS'] == '28'
    assert scores['814c5368']['provisional'] == 'yes'
    assert scores['814c5368']['lpu_only'] == 'no'
    assert scores['29ab2852']['LDS'] == '21'
    assert scores['29ab2852']['lpu_only'] == 'no'
    assert scores['9094ca58-83ec']['status'] == 'UNSCORED'
    text = (ROOT / 'research' / 'audit_red.md').read_text(encoding='utf-8')
    assert '903, reached' in text
    assert 'MIWA LS7' in text
