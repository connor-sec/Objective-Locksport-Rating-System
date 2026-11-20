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


def test_red_decisions_2026_11_19():
    scores, _ = audit_red.load()
    series = scores['2ff8a738']
    specimen = scores['2ff8a738-specimen']
    assert series['status'] == 'UNSCORED'
    assert specimen['status'] == 'UNSCORED'
    assert specimen['belt'] == 'Red'
    assert specimen['LDS'] == ''
    assert '5 serrated levers' in specimen['missing_input']
    assert '6 serrated levers' in specimen['missing_input']
    bramah = scores['c640fe2c']
    assert bramah['status'] == 'UNSCORED'
    assert bramah['missing_input'].startswith('shape of slider row not stated')
    assert 'seven sliders' in bramah['missing_input']
    assert bramah['sources'].startswith('https://www.mattblaze.org/photos/misc/bramah/')
    assert '10 levers' in scores['169b80e3']['missing_input']
    assert '11 lever' in scores['169b80e3']['missing_input']
    assert '6 ailettes' in scores['9c5f4539']['missing_input']
    assert '7 pins' in scores['9c5f4539']['missing_input']
    for lid in ('281aa393', '03cbfaa5', '49b2c746'):
        assert scores[lid]['status'] == 'UNSCORED'
    text = (ROOT / 'research' / 'audit_red.md').read_text(encoding='utf-8')
    assert '## Decisions made (2026-11-19, Connor)' in text
    assert '`2ff8a738-specimen`' in text
