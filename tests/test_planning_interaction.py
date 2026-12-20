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


def test_outcome_placement_regression_cases():
    text = (ROOT / "skills/dev-plan/references/outcome-placement.md").read_text()
    cases = {
        "Existing fit": ("repository-local identity", "exit criterion requires"),
        "Distinct new outcome": ("verifies its contents", "only after approval"),
        "Reasoned none": ("comparison", "no distinct new milestone", "choose none"),
        "Missing parent": ("no parent", "no milestone", "empty parent fields never"),
    }
    for case, required in cases.items():
        row = next(line for line in text.splitlines() if line.startswith(f"| {case} |"))
        for phrase in required:
            assert phrase in row, (case, phrase)
    for rule in (
        "Inspect open milestones in each target", "related work alone does not qualify",
        "A missing parent or a parent with no milestone is insufficient evidence",
        "GitHub milestones are repository-local and are not inherited",
        "Carry the approved\nepic milestone to same-repository children",
        "ask which local milestone applies", "Read back each published milestone",
        "mismatch or failed\nreadback is incomplete publication",
    ):
        assert rule in text


def test_placement_reaches_spec_breakdown_review_and_publication():
    spec = (ROOT / "skills/to-spec/SKILL.md").read_text()
    assert "single-ticket and multi-ticket paths" in spec
    assert "Check the outcome placement record above" in spec
    tickets = (ROOT / "skills/to-tickets/SKILL.md").read_text()
    for section in ("### 3. Draft", "### 3a.", "### 4.", "### 5."):
        part = tickets.split(section, 1)[1].split("\n### ", 1)[0]
        assert "placement" in part, section
    plan = (ROOT / "skills/dev-plan/SKILL.md").read_text()
    assert "(references/outcome-placement.md)" in plan
