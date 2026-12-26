"""The 8-slider BiLock is two rows of 4, one sidebar each (3.3.7)."""
import csv
from pathlib import Path

import pytest
import olrs

ROOT = Path(__file__).resolve().parents[1]

@pytest.mark.parametrize('lock_id, mastered, low, high', [
    ('0b1a28ce', (2, 0), 35, 45),
    ('1ca633a8', (4, 3), 24, 28),
])
def test_bilock_8_is_two_rows_of_four(lock_id, mastered, low, high):
    rows = [(4, 'slider', 6), (4, 'slider', 6)]
    assert [olrs.lds(olrs.apply_mastered(rows, m), False)[1] for m in mastered] == [low, high]
    with open(ROOT / 'data' / 'olrs_scores_other_belts.csv', newline='', encoding='utf-8') as f:
        row = next(r for r in csv.DictReader(f) if r['lpu_id'] == lock_id)
    assert (row['LDS_low'], row['LDS_high'], row['provisional'], row['lpu_only']) == (str(low), str(high), 'yes', 'yes')
    assert 'derived' in row['missing_input']
