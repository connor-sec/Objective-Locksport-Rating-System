"""The Black-belt audit report matches the score files and does not invent a score."""
import re
from pathlib import Path

import audit_black

ROOT = Path(__file__).resolve().parents[1]


def test_report_matches_the_script():
    generated = audit_black.build_report()
    committed = (ROOT / 'research' / 'audit_black.md').read_text(encoding='utf-8')
    assert generated == committed


def test_all_black_locks_are_listed_and_30c_flag_only():
    scores, snap = audit_black.load()
    black = [e for e in snap.values() if str(e['belt']).startswith('Black')]
    assert len(black) == 101
    text = (ROOT / 'research' / 'audit_black.md').read_text(encoding='utf-8')
    ids = re.findall(r'\| `([0-9a-f]{8})` \|', text)
    assert set(ids) == {e['id'] for e in black}
    assert scores['5a4310d5']['lpu_only'] == 'no'
    assert scores['5a4310d5']['LDS'] == '52'
    assert scores['a2bd7f1e']['LDS'] == '51'
    assert scores['a2bd7f1e']['lpu_only'] == 'no'
    assert scores['ccdbffbf']['LDS'] == '78'
    assert scores['ccdbffbf']['provisional'] == 'yes'
    assert scores['ccdbffbf']['lpu_only'] == 'no'
    assert len(audit_black.NOCOUNT) == 37
    assert '903, reached' in text
