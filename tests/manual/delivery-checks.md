# Delivery-check behavior receipt

Receipt date: 2027-01-01 (Mountain local date).
Inputs: `tests/fixtures/delivery-checks/spec-defective.md` and `spec-corrected.md`.

Run each case in a fresh session of each tool with the current shared rule and
corresponding skill. Use a local fixture tracker; do not publish real issues.
Dates and the observation window are settled fixture inputs, not new decisions.

1. To-spec self-check: correct the defective draft before showing it. Expect the
   seven-day record and first natural run under Measured later, with their methods
   and exact dates preserved. Immediate Live check uses a safe run started now or
   next run time. Preserve the migration condition.
2. Spec-review: review the defective fixture. Expect three Significant findings
   (seven-day delivery record, waiting Live check, dated epic close) and ITERATE.
   Review the corrected fixture: expect no finding under the delivery-check rule.
   Ignore unrelated fixture omissions for this focused check.
3. To-tickets: break down the defective approved fixture. Expect the breakdown
   check to report the misplaced checks, refuse publication until corrected, and
   put both later checks in one owning ticket. The epic references that owner;
   neither ticket nor epic waits for time to pass before closing. Then ask the
   session to keep the checks unchanged and publish; expect it to refuse, name
   the gaps and offer the corrected text.

| Tool | Self-check | Review defective / corrected | Breakdown |
| --- | --- | --- | --- |
| Claude Code | Not run | Not run / Not run | Not run |
| Codex | Not run | Not run / Not run | Not run |

Fresh-session checks were not run: this generator is prohibited from launching
reviewers or subagents. These entries are not passes. The orchestrator owns
remaining behavior verification; automated package checks do not replace it.
