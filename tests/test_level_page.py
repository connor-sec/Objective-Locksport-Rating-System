"""The title rules in index.html, run with Node against the real score files."""
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
pytestmark = pytest.mark.skipif(not shutil.which('node'), reason='needs Node')

SETUP = """
const fs = require('fs'), read = f => fs.readFileSync(ROOT + '/data/' + f, 'utf8');
const rows = [...OLRS.csv(read('olrs_scores.csv')), ...OLRS.csv(read('olrs_scores_other_belts.csv'))];
const all = OLRS.locks(rows, JSON.parse(read('lpu_snapshot.json')));
const get = id => all.find(l => l.id === id), pick = (...ids) => ids.map(get);
const made = (n, points, type, line) => ({ id: 'x' + n, name: 'x' + n, line: line || 'line' + n, type, points, high: points });
"""

def run(js):
    logic = re.search(r'<script id="logic">(.*?)</script>', (ROOT / 'index.html').read_text(encoding='utf-8'), re.S).group(1)
    code = f'const ROOT = {json.dumps(str(ROOT))};\n{logic}\n{SETUP}\nconsole.log(JSON.stringify((() => {{ {js} }})()));'
    out = subprocess.run(['node', '-e', code], capture_output=True, text=True, encoding='utf-8')
    assert out.returncode == 0, out.stderr
    return json.loads(out.stdout)

def test_best_15_exact_scores_match_the_readme():
    got = run("const s = new Set(rows.filter(r => r.status === 'SCORED').map(r => r.lpu_id)); return OLRS.rate(all.filter(l => s.has(l.id))).total")
    assert f'**{got}**' in (ROOT / 'README.md').read_text(encoding='utf-8')

def test_every_lock_loads_and_unscored_is_not_zero():
    n, unscored, zeros = run('return [all.length, all.filter(l => l.points === null).length, all.filter(l => l.points === 0).length]')
    assert (n, zeros) == (876, 0)
    assert unscored == n - run("return rows.filter(r => r.status !== 'UNSCORED').length")

def test_a_range_counts_its_lower_score():
    assert run("const l = get('0b1a28ce'); return [l.points, l.high, OLRS.rate([l]).total]") == [35, 45, 35]

def test_only_two_locks_from_one_product_line_count():
    assert run("return OLRS.rate(pick('ab1e901f', 'e3058619', '0b1a28ce')).total") == 62 + 54
    assert run("return OLRS.rate(pick('5a91e6a5', '38289b36', '562e964e')).total") == 4  # Master Lock #1, #2, #3

def test_the_same_lock_again_is_half_then_nothing():
    assert run("return OLRS.rate(pick('ab1cdc56', 'ab1cdc56', 'ab1cdc56')).total") == 26 + 13

def test_unscored_locks_add_nothing_and_do_not_count_as_opens():
    got = run("const u = all.find(l => l.points === null); const r = OLRS.rate([u]); return [r.total, r.level, r.items.length]")
    assert got == [0, -1, 0]

def test_points_alone_do_not_give_a_title():
    many = "const t = ['Slider', 'Lever', 'Dimple', 'Wafer']; const o = Array.from({length: 15}, (_, i) => made(i, 70, t[i % N])); return OLRS.rate(o, SAID).title"
    both = '{ single: true, gut: true }'
    assert run(many.replace('N]', '4]').replace('SAID', both)) == 'Grandmaster'
    assert run(many.replace('N]', '3]').replace('SAID', both)) == 'Federated Master'
    assert run(many.replace('N]', '4]').replace('SAID', '{ single: true }')) == 'Craftsman'
    assert run(many.replace('N]', '4]').replace('SAID', '{}')) == 'Journeyman'

def test_only_the_best_15_count():
    assert run("return OLRS.rate(Array.from({length: 20}, (_, i) => made(i, i + 1, 'Lever'))).total") == sum(range(6, 21))
