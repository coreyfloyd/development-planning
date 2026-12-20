"""Protect the shared interview protocol shipped to both planning clients."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "skills/dev-plan/references/user-interaction.md"


def test_codex_install_carries_same_contract_as_claude_package(tmp_path):
    home = tmp_path / "codex"
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts/install-codex.py"), "--codex-home", str(home)],
        capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    installed = home / "skills/dev-plan/references/user-interaction.md"
    assert installed.read_bytes() == CONTRACT.read_bytes()
    for skill in ("dev-plan", "strawman", "grilling", "to-spec", "to-tickets"):
        assert (home / "skills" / skill / "SKILL.md").read_bytes() == (
            ROOT / "skills" / skill / "SKILL.md"
        ).read_bytes()


def test_outcome_placement_is_shared_by_both_clients(tmp_path):
    home = tmp_path / "codex"
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts/install-codex.py"),
         "--codex-home", str(home)], capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    relative = Path("dev-plan/references/outcome-placement.md")
    assert (home / "skills" / relative).read_bytes() == (
        ROOT / "skills" / relative
    ).read_bytes()
