"""Protect the shared, non-exhaustive reuse rule and its client delivery."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
RULE = Path("dev-plan/references/existing-systems.md")
STAGES = ("dev-plan", "strawman", "grilling", "to-spec", "spec-review")
WORDING = (
    "**Can an existing system do 90% of this?** Apply "
    "[the shared existing-systems rule](../dev-plan/references/existing-systems.md) "
    "to every addition."
)


def test_every_stage_uses_the_shared_rule():
    for stage in STAGES:
        text = (ROOT / "skills" / stage / "SKILL.md").read_text()
        assert "../dev-plan/references/existing-systems.md" in text
        assert WORDING in text
        assert "For an infrastructure addition" not in text
        assert "adds a module, service, controller, store, or process" not in text
    rule = (ROOT / "skills" / RULE).read_text()
    assert "pages, forms, settings, stores, services, jobs, entry points" in rule
    assert ("The check covers every feature of an existing system and is not "
            "limited to the listed examples.") in rule
    for required in ("source files", "no-overlap result", "adds nothing",
                     "Significant", "`ITERATE`", "keyboard shortcut", "backing store"):
        assert required in rule
    for required in ("Measurement, data collection, audit and reporting code",
                     "one-off script a pilot depends on", "each relevant existing data source",
                     "per-task usage", "usage summaries and cost reports",
                     "task ID, token count and interval", "report reading the log",
                     "only daily totals", "collect only that"):
        assert required in rule


def test_codex_receives_claudes_rule_and_review_instructions(tmp_path):
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts/install-codex.py"),
         "--codex-home", str(tmp_path)], capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    for relative in (RULE, *(Path(stage) / "SKILL.md" for stage in STAGES)):
        assert (tmp_path / "skills" / relative).read_bytes() == (
            ROOT / "skills" / relative
        ).read_bytes()
    review = (tmp_path / "skills/spec-review/SKILL.md").read_text()
    assert "including a duplicate page-backed feature even when the page is mentioned" in review
    assert "Reusing the feature or demonstrating a documented capability gap clears this check" in review
    assert "Duplicate collection is Significant and requires `ITERATE`" in review
    assert "duplicate data and source" in review
