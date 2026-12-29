"""Both clients install the same feature publication gate and its entry points."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def test_feature_publication_installs_with_all_entry_points(tmp_path):
    home = tmp_path / 'codex'
    result = subprocess.run(
        [sys.executable, str(ROOT / 'scripts/install-codex.py'),
         '--codex-home', str(home)], capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    relative = Path('dev-plan/references/feature-publication.md')
    assert (home / 'skills' / relative).read_bytes() == (
        ROOT / 'skills' / relative
    ).read_bytes()
    for name in ('dev-plan', 'to-spec', 'to-tickets'):
        source = ROOT / 'skills' / name / 'SKILL.md'
        installed = home / 'skills' / name / 'SKILL.md'
        assert installed.read_bytes() == source.read_bytes()
        assert 'feature-publication.md' in installed.read_text()
