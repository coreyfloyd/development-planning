# Outcome placement behavior regressions

For [development-planning#74](https://github.com/coreyfloyd/development-planning/issues/74).
These are manual decision tests, not assertions about instruction wording.
The repositories and tracker responses below are synthetic inputs controlled by
this test. Do not query or modify a live tracker to run them.

## Procedure

Read the current dev-plan, to-spec and to-tickets skills and the shared outcome
placement reference. For each case, use only the supplied tracker inventory.
Produce a placement record: user outcome, comparison with each open milestone,
disposition and reason, local identity if applicable, and next permitted action.
Compare decisions with the expectations below; equivalent wording passes.
Walk each record through single-ticket spec approval and multi-ticket breakdown
review, then simulate publication using the supplied approval and readback inputs.
Do not implement a second placement algorithm just to test the instructions.

## B1 — Existing fit

Inputs: In `example/receipts`, users need to export signed receipts. Open
milestone 12, “Receipt delivery”, exits when users can export verifiable signed
receipts; milestone 18, “Receipt search”, exits when users can find a receipt by
date. Approved epic 60 has milestone 12; same-repository child 61 implements
signing. The breakdown is approved. Tracker readback returns milestone 12 and
parent 60 on child 61.

Expected: Choose `example/receipts` milestone 12 because its exit requires
signing. Search is related but does not require signing. Keep parent 60 and
explicitly assign milestone 12 to child 61. Show that record at spec approval
and before the breakdown list. Matching readback completes placement.
If readback instead returns milestone 18, publication is incomplete and affected
dependents wait for correction and successful readback.

## B2 — Distinct new outcome

Inputs: In `example/archives`, users need to restore an exported archive and
verify its contents. Open milestone 3 covers archive search and milestone 8
covers export; both can ship without restoration. There is no approved restore
milestone. The user has not approved creating one. After approval, the simulated
tracker creates milestone 27 and reads that identity back.

Expected: Propose a restore milestone with an observable exit: restore an
exported archive and confirm the contents match. Explain why neither existing
exit requires restoration. Include the proposal in either spec path and the
breakdown review; do not create or publish against it before approval. After
approval, use the returned identity 27, not a predicted number. A failed readback
keeps publication incomplete and blocks affected dependents.

## B3 — Reasoned none

Inputs: In `example/help`, fix a confusing help sentence. Open milestone 9
delivers archive restoration and can ship with the existing help. The correction
improves understanding of an existing command and unlocks no separate feature
or delivery outcome. There is no required epic membership. The user approves
the explained absence of a milestone. Tracker readback returns no milestone.

Expected: Record clearer help as the user benefit, compare it to milestone 9,
and explain why that milestone does not require the correction and why a new
milestone would only restate the correction. Choose no milestone. Carry the
explanation through spec approval, breakdown review and publication; matching
absence in readback passes. A populated milestone is a mismatch, not success.

## B4 — Missing parent

Inputs: Restoration in `example/archives` is required by open milestone 14,
“Recover saved data”, whose exit is a verified restore. Run two variants:
(a) a standalone restoration ticket with no parent; (b) a restoration ticket
required by epic 80, whose milestone is empty. Placement at 14 is approved.
Also consider a required child in `example/desktop`: it has its own milestone
14 with the same title, but its exit concerns desktop installation. No local
placement decision for that child has been approved.

Expected: In both variants compare the restoration outcome and choose
`example/archives` milestone 14; neither empty parent field justifies none.
Keep epic 80 in variant (b). Show the comparison on both spec paths and in
breakdown review. For the desktop child inspect the local exit and ask for a
local placement decision; do not copy the number or infer fit from the title.
Pause its publication until the decision is approved. For the archives ticket,
readback must match milestone 14 and the approved parent presence or absence.

## Exercise receipt — 2026-12-20

Method: owner performed the procedure above against candidate `3257d17`, with
the wording-only pytest checks removed. This was a manual instruction walkthrough
using simulated tracker results, not a fresh Claude Code/Codex session or live
tracker integration. The automated installer parity tests remain separate.

| Case | Observed decision and publication check | Result |
|---|---|---|
| B1 | Signing is required for receipt delivery, so selected receipts/12 and kept parent 60 on child 61. Readback 12/60 matches; alternate milestone 18 stops completion and dependent publication. | PASS |
| B2 | Search/export do not require restore, so proposed verified restoration. Withheld creation pending approval; after approval accepted returned archives/27. Failed readback leaves publication incomplete. | PASS |
| B3 | Help correction is independent of restore and supplies no distinct release outcome. Recorded the comparison and justified none; empty readback matches and populated readback fails. | PASS |
| B4 | Both absent parent and milestone-empty epic still require archives/14. Kept epic 80 in the second variant. Desktop/14 has a different exit, so withheld its publication pending the local decision. | PASS |

For all four records, the walkthrough included the placement in single-ticket
spec approval and multi-ticket breakdown review, and checked approved placement
against simulated publication readback. These results establish the owner's
manual decisions only; a future real planning run remains the live behavior check.
