"""Formula pieces. These follow src/olrs.py. They do not change a score."""
import math
import pytest
import olrs

def test_q_and_c_and_p_when_f_is_one():
    s = olrs.POS['pin']
    f = olrs.F[1]
    assert f == 1.0
    q = (1 + f) / 2
    c = s ** (1 - f) * math.log2(s) ** f
    assert q == 1.0
    assert c == pytest.approx(math.log2(s))
    assert olrs.prow(4, 'pin', 1) == pytest.approx(c * 4)

def test_q_and_c_and_p_when_f_is_below_one():
    s = olrs.POS['disc']
    f = olrs.F[6]
    assert f < 1
    q = (1 + f) / 2
    n = 9
    c = s ** (1 - f) * math.log2(s) ** f
    p = c * (1 - q ** n) / (q ** n * (1 - q))
    assert olrs.prow(n, 'disc', 6) == pytest.approx(p)

def test_merge_is_one_row_whose_n_is_the_sum():
    # f = 1, so P is linear in n. The first README's merge (add n) equals one row of the sum.
    # The scorer has no separate merge operation; a merged lock is entered as that one row.
    assert olrs.prow(10, 'pin', 1) == pytest.approx(olrs.prow(4, 'pin', 1) + olrs.prow(6, 'pin', 1))

def test_merge_is_not_the_product_of_the_rows():
    merged = olrs.prow(10, 'pin', 1)
    multiplied = olrs.prow(4, 'pin', 1) * olrs.prow(6, 'pin', 1)
    assert merged != pytest.approx(multiplied)

def test_multiply_composes_rows():
    # Fichet 450 v3: two wafer rows, false gate, no blocker → 57
    w, lds = olrs.lds([(5, 'wafer', 6), (5, 'wafer', 6)], False)
    assert lds == 57
    p = olrs.prow(5, 'wafer', 6) ** 2
    assert w == pytest.approx(math.log2(p))

def test_blocker_multiplies_p_by_four():
    w0, _ = olrs.lds([(5, 'lever', 7)], False)
    w1, _ = olrs.lds([(5, 'lever', 7)], True)
    assert w1 - w0 == pytest.approx(2.0)  # log2(4)
    assert olrs.lds([(5, 'lever', 7)], True)[1] == 36

def test_lds_clamps_at_both_ends():
    assert olrs.lds([(1, 'pin', 1)], False)[1] == 0
    assert olrs.lds([(30, 'lever', 7), (30, 'lever', 7)], True)[1] == 100

def test_eight_reference_checks():
    assert olrs.check_refs(verbose=False) is True
    expected = {
        'Master Lock #5': 2,
        'Abloy Classic': 38,
        'Kaba Penta': 39,
        'Fichet 450': 57,
        '6 pin r5 x 5 slider r2': 40,
        'BiLock 12 unmastered': 62,
        'Abloy Protec2': 68,
        'NATO Mersey 14': 82,
    }
    for name, rows, blocker, exp in olrs.REFS:
        assert expected[name] == exp
        assert olrs.lds(rows, blocker)[1] == exp
