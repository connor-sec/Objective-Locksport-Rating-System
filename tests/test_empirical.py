"""The study's rank correlation handles ties, and the docs quote the current result."""
import json
import math
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / 'research' / 'empirical'
sys.path.insert(0, str(STUDY))
from ranks import avg_rank, spearman  # noqa: E402

def test_ties_share_their_average_rank():
    assert avg_rank([10, 20, 20, 5]) == [2, 3.5, 3.5, 1]
    assert avg_rank([7, 7, 7]) == [2, 2, 2]

def test_spearman_without_ties():
    assert spearman([1, 2, 3, 4], [10, 20, 30, 40]) == pytest.approx(1)
    assert spearman([1, 2, 3, 4], [4, 3, 2, 1]) == pytest.approx(-1)

def test_spearman_with_ties():
    # Ranks 1,2,3,4 against 1,2.5,2.5,4: 4.5 / sqrt(5 * 4.5)
    assert spearman([1, 2, 3, 4], [1, 2, 2, 3]) == pytest.approx(4.5 / math.sqrt(22.5))

def test_order_of_tied_items_does_not_matter():
    x, y = [1, 2, 3, 4, 5], [26, 26, 26, 40, 10]
    assert spearman(x, y) == pytest.approx(spearman(x[::-1], y[::-1]))

def test_a_constant_side_has_no_correlation():
    assert math.isnan(spearman([1, 2, 3], [5, 5, 5]))

@pytest.mark.parametrize('path', ['README.md', 'AUDIT.md'])
def test_docs_quote_the_current_result(path):
    h1 = json.loads((STUDY / 'results_main.json').read_text(encoding='utf-8'))['H1']
    text = (ROOT / path).read_text(encoding='utf-8')
    lo, hi = (f'{v:.2f}'.replace('-', '−') for v in h1['ci'])
    assert f"is **{h1['rho']:.2f}**" in text
    assert f"{h1['n_locks']} " in text.split(f"is **{h1['rho']:.2f}**")[1][:30]
    assert f'**{lo} to {hi}** crosses zero' in text
