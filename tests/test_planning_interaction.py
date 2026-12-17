"""Protect the shared interview protocol shipped to both planning clients."""
from pathlib import Path
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "skills/dev-plan/references/user-interaction.md"


@pytest.mark.parametrize("skill", ["dev-plan", "strawman", "grilling", "to-spec", "to-tickets"])
def test_each_interactive_entrypoint_loads_shared_contract(skill):
    text = (ROOT / "skills" / skill / "SKILL.md").read_text()
    assert "user-interaction.md" in text
    assert "Read" in text.split("user-interaction.md")[0].split("\n\n")[-1]


def test_round_delivery_requires_user_answers_and_retains_handoff_evidence():
    text = " ".join(CONTRACT.read_text().split())
    for requirement in (
        "launching repository agent", "user channel", "Q1", "recommendation",
        "delivery reference", "user's answers", "answer source",
        "Elapsed time", "not an answer", "partial", "unavailable",
        "shared understanding",
    ):
        assert requirement in text


def test_spec_entry_blocks_unanswered_grilling_before_writing():
    text = (ROOT / "skills/to-spec/SKILL.md").read_text()
    gate = text.split("1. **Confirm the interview is finished.**", 1)[1].split("2. **", 1)[0]
    for requirement in ("before drafting", "delivered", "answers", "confirmation", "return to `grilling`"):
        assert requirement in gate
    assert "goes in the spec's `## Open questions`" not in gate
    contract = CONTRACT.read_text()
    assert "investigation or direction pick" in contract
    assert "does not substitute" in contract


def test_all_user_decision_checkpoints_share_the_wait_rule():
    text = " ".join(CONTRACT.read_text().split())
    for checkpoint in (
        "direction choice", "design offer", "grilling round", "test seams",
        "ticket count", "spec-review", "spec approval", "breakdown approval",
        "cross-repository milestone", "execution mode",
    ):
        assert checkpoint in text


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
