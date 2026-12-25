"""Exercise real package discovery and installation into isolated tool homes."""
import os
from pathlib import Path
import re
import subprocess
import sys

from test_planning_skill_setup_refs import ROOT, SKILLS


def install(home, *args):
    return subprocess.run([sys.executable, str(ROOT / 'scripts/install-codex.py'),
                           '--codex-home', str(home), *args], capture_output=True, text=True)


def test_installer_links_all_skills_and_reinstall_is_idempotent(tmp_path):
    home = tmp_path / 'codex'
    for _ in range(2):
        result = install(home)
        assert result.returncode == 0, result.stderr
        for name in SKILLS:
            assert (home / 'skills' / name).is_symlink()
            assert (home / 'skills' / name / 'SKILL.md').read_bytes() == (ROOT / 'skills' / name / 'SKILL.md').read_bytes()
    assert not (home / 'hooks.json').exists()
    assert not (home / 'config.toml').exists()


def test_both_clients_ship_the_same_skills():
    # Claude Code discovers the plugin's skills/ tree; Codex installs the SKILLS list.
    assert set(SKILLS) == {path.name for path in (ROOT / 'skills').iterdir() if path.is_dir()}


def test_design_options_has_its_required_steps():
    text = (ROOT / 'skills/design-options/SKILL.md').read_text()
    assert re.findall(r'^## \d\. (\w+)$', text, flags=re.M) == ['Draw', 'Label', 'Verify', 'Ask']


def test_collision_is_reported_before_any_links_are_written(tmp_path):
    skills = tmp_path / 'skills'
    skills.mkdir()
    (skills / 'to-spec').mkdir()
    result = install(tmp_path)
    assert result.returncode != 0
    assert 'to-spec' in result.stderr
    assert {p.name for p in skills.iterdir()} == {'to-spec'}


def test_dangling_foreign_link_is_preserved(tmp_path):
    skills = tmp_path / 'skills'
    skills.mkdir()
    link = skills / 'grilling'
    link.symlink_to(tmp_path / 'missing')
    result = install(tmp_path)
    assert result.returncode != 0
    assert os.readlink(link) == str(tmp_path / 'missing')
    assert len(list(skills.iterdir())) == 1


def test_incomplete_source_stops_before_installation(tmp_path):
    import shutil
    package = tmp_path / 'package'
    shutil.copytree(ROOT / 'scripts', package / 'scripts')
    result = subprocess.run([sys.executable, str(package / 'scripts/install-codex.py'),
                             '--codex-home', str(tmp_path / 'home')], capture_output=True, text=True)
    assert result.returncode != 0
    assert not (tmp_path / 'home').exists()
