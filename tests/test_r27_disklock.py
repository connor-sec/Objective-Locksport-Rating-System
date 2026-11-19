"""R27 ranks rotating finger pins as sliders only when the other inputs exist.

The Disklock Pro / Novel LPU row is two score rows. Pro keeps 56. Novel is unscored.
"""
import json
from pathlib import Path

import olrs

ROOT = Path(__file__).resolve().parents[1]


def _entry(lid):
    data = json.load(open(ROOT / 'data' / 'lpu_snapshot.json', encoding='utf-8'))
    return next(x for x in data if x['id'] == lid)


def _row(lid):
    return olrs.append_disklock_novel(olrs.build([_entry(lid)]))[0]


def test_rotating_finger_pins_stay_unscored_without_a_gate():
    combi = _row('7168d463')
    assert combi['status'] == 'UNSCORED'
    assert combi['LDS'] == ''
    assert 'slider' in combi['missing_input']
    assert 'serrated' in combi['missing_input']
    gin = _row('fb51b475')
    assert 'pin count' in gin['missing_input']
    sk6 = _row('108549ba')
    assert 'tapered' in sk6['missing_input']
    # A lower belt is not rescored by the rule.
    red = _row('66d1ab72')
    assert red['belt'] == 'Red'
    assert red['status'] == 'UNSCORED'
    assert red['LDS'] == ''


def test_disklock_pro_stays_56_and_novel_is_its_own_row():
    rows = {r['lpu_id']: r for r in olrs.append_disklock_novel(olrs.build([_entry('1a7a23d4')]))}
    pro = rows['1a7a23d4']
    novel = rows['1a7a23d4-novel']
    assert pro['lock'] == 'Abloy Disklock Pro'
    assert pro['status'] == 'SCORED'
    assert pro['LDS'] == 56
    assert novel['status'] == 'UNSCORED'
    assert novel['LDS'] == ''
    assert novel['lpu_id'].startswith('1a7a23d4')
    text = (ROOT / 'data' / 'olrs_scores.csv').read_text(encoding='utf-8')
    assert '1a7a23d4-novel' in text
