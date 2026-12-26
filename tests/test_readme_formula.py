"""The formula, f table and example in the README have to match src/olrs.py."""
import math
import re

import pytest
import olrs

def text(name):
    with open(olrs.os.path.join(olrs.ROOT, name), encoding='utf-8') as f:
        return f.read()

SECTION = text('README.md').split('## How a score is calculated', 1)[1].split('\n## ', 1)[0]
BLOCK = SECTION.split('```')[1]

def expression(line_start):
    """The right side of the one line that starts with line_start, as Python."""
    lines = [l for l in BLOCK.splitlines() if l.startswith(line_start)]
    assert len(lines) == 1, line_start
    e = lines[0].split(' = ', 1)[1].split('    ')[0].split(', kept')[0]
    return e.replace('log2 s', 'log2(s)').replace('−', '-').replace('×', '*').replace('^', '**')

def run(line_start, **names):
    return eval(expression(line_start), {'log2': math.log2, 'round': round}, names)

def f_table(doc):
    rows = re.findall(r'^\| ([1-7]) \| [^|]+ \| ([01](?:\.\d+)?) \|$', doc, re.M)
    return {int(rank): float(f) for rank, f in rows}

@pytest.mark.parametrize('name', ['README.md', 'RULES.md'])
def test_f_table_matches_the_scorer(name):
    assert f_table(text(name)) == olrs.F

def test_written_row_formula_matches_the_scorer():
    for kind, s in olrs.POS.items():
        for rank, f in olrs.F.items():
            for n in range(1, 21):
                q = run('q = ', f=f)
                c = run('c = ', s=s, f=f)
                P = run('P = c × n', c=c, n=n) if f == 1 else run('P = c × (1', c=c, q=q, n=n)
                assert P == pytest.approx(olrs.prow(n, kind, rank))

def test_written_lds_and_blocker_match_the_scorer():
    assert '× 4 if there is a blocker' in BLOCK
    for name, rows, blocker, expected in olrs.REFS:
        P = math.prod(olrs.prow(*r) for r in rows) * (4 if blocker else 1)
        assert max(0, min(100, run('LDS = ', P_total=P))) == expected, name

def test_worked_example():
    m = re.search(r'(\d+) discs, s = (\d+), rank (\d) so f = 0, with a blocker\. '
                  r'P_total = 6 × ([\d,]+) × 4 = ([\d,]+), so the LDS is (\d+)', SECTION)
    n, s, rank, tries, total, lds = (int(g.replace(',', '')) for g in m.groups())
    assert s == olrs.POS['disc']
    assert olrs.prow(n, 'disc', rank) == pytest.approx(s * tries)
    assert total == s * tries * 4
    assert olrs.lds([(n, 'disc', rank)], True)[1] == lds
