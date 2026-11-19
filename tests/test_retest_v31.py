"""The v3.1 retest report is produced by src/retest_v31.py and matches the scores."""
from pathlib import Path

import retest_v31

ROOT = Path(__file__).resolve().parents[1]


def test_committed_report_matches_the_script():
    generated = retest_v31.build_report()
    committed = (ROOT / 'research' / 'v31_retest.md').read_text(encoding='utf-8')
    assert generated == committed


def test_worksheet_arithmetic_and_current_top15():
    sheets = retest_v31.worksheet_sheets()
    assert len(sheets) == 16
    scores = [s['v23'] for s in sheets]
    assert sum(sorted(scores, reverse=True)[:15]) == 622
    total, picked = retest_v31.top15_sum(retest_v31.load_scores(), retest_v31.load_snapshot())
    assert len(picked) == 15
    assert total == 862
    text = (ROOT / 'research' / 'v31_retest.md').read_text(encoding='utf-8')
    assert '622' in text
    assert '862' in text
    assert 'f29a212f' in text


def test_curtain_list_is_the_file():
    assert len(retest_v31.curtain_ids()) == 31
