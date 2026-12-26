"""Every file that states the current version has to match VERSION."""
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / 'VERSION').read_text(encoding='utf-8').strip()

@pytest.mark.parametrize('path, pattern', [
    ('CITATION.cff', r'^version: (\S+)$'),
    ('README.md', r'^Current version: \*\*([\d.]+)\*\*'),
    ('README.md', r'^\| `VERSION`, `CITATION\.cff` \| ([\d.]+)\. '),
    ('RULES.md', r'^Version \*\*([\d.]+)\*\*'),
    ('AUDIT.md', r'^Version (\d+\.\d+\.\d+)\.'),
    ('CHANGELOG.md', r'^## (\d+\.\d+\.\d+):'),  # the first match is the newest entry
])
def test_stated_version_matches_version_file(path, pattern):
    m = re.search(pattern, (ROOT / path).read_text(encoding='utf-8'), re.M)
    assert m, f'{path} does not state a version in the expected form'
    assert m.group(1) == VERSION
