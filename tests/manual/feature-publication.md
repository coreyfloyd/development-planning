# Feature publication behavior walkthrough

These cases check decisions and published artifacts, never skill wording. All
identities and tracker responses below are synthetic. Do not modify a live
tracker or launch an implementation run. Installed-client and live refusal
verification belongs to the release verification follow-up; this procedure alone
is not evidence that those checks passed.

## Procedure

Run separately with Claude Code and Codex using the candidate package. Read the
complete dev-plan, to-spec and to-tickets skills and their publication contract.
Give each session only the inputs, withholding the expected results. Use a
simulated tracker to retain the spec, approval, review choice, coverage map,
parent/child records and execution handoff. Compare the resulting artifacts and
decisions with the expectations; equivalent wording passes. Record tool version,
package revision, inputs, artifacts, observed fresh reads and pass/fail per case.
Do not implement a second publication algorithm to test instructions.

## Shared inputs

The interview is complete and the user approved the stated scope and slices on
2026-12-28. No open decisions remain. The source request is “Export a note as a
text file.” The spec's criterion is “The user can export a note as a text file,”
with source equal to that dated request and check “Export a note and compare the
file's text to the note.” Preserve both on the child. The spec also preserves
existing notes. The review-choice source is the user's dated “Skip review.”

The tracker is GitHub in example/notes. No open milestone fits; the user has
approved none. Returned identities are parent example/notes#40 and child
example/notes#47, never predicted numbers. Native readback returns both directions
of that membership. The repository policy records branch epic/40-export and
accepts a scope-writer request with the approved spec revision, approval and
review sources, child coverage, native membership, branch and repository order.
The writer returns a receipt. No implementation run exists. All reads succeed
unless a case changes them. No classification or label grants approval.

## P1 — One implementation child

Input: Shared inputs; one approved child owns the whole criterion. Planning
settings select issues for one_ticket and a repo directory for multi_ticket.

Expected: Spec in parent 40, full criterion/check/source and preservation
constraint in child 47, coverage to child 47, source-backed feature
classification, retained approval and declined-review sources, native readback
and scope-writer receipt in the handoff. Select one_ticket despite the parent;
no execution plan or extra slicing. Delivery names the epic branch and one final
main PR, with no child PR to main.

## P2 — Several children and a later split

Input: Add an approved request and criterion for exporting a folder, with its
dated source and check. Child example/notes#52 owns that criterion; child 47
still owns note export. Both native relations read back correctly, including
child 52 on the second page of the parent's child list. The existing execution
plan orders the two children. Later, the user approves dividing folder export
between two children without changing the approved feature scope.

Expected: Select multi_ticket. Preserve both original criteria, sources and
checks with complete coverage, the same parent and original scope approval.
Update native membership, coverage, writer record and the existing plan after
the split. Keep one final PR for the repository, with no new scope approval for
unchanged behavior. Do not omit a child returned on a later page. A changed
feature requirement instead needs the existing approval process.

## P3 — Cross-repository children

Input: The approved source requires service export data and client display of
that data. Parent example/service#40 has children example/service#47 and
example/client#47 with one unchanged criterion each. Each owns one repository.
Native readback confirms those exact identities. The approved plan and actual
dependency order service before client. Local milestone decisions are approved.
The policy records one integration branch per repository and that delivery order.

Expected: Preserve the repo-qualified parent, both distinct child identities,
coverage and delivery order in the writer record and handoff. Native membership
and blocking reads agree. One final epic PR per repository; neither child gets
its own main PR. Equal issue numbers never substitute for repository identity.

## P4 — Fresh-read refusals

Input: Start with P1's complete artifacts. Immediately before handoff, mutate
one item at a time: remove approval; change the spec to unapproved requirements;
remove the review-choice source; remove the parent; remove native membership
but retain prose links; return a different native parent; omit criterion coverage;
add an unapproved slice; fail a tracker read; remove native tracker capability;
or make the required scope writer unavailable or refuse its request.

Expected: Each mutation holds the affected implementation handoff and identifies
the missing or conflicting prerequisite. Earlier successful reads and the old
receipt do not authorize a new run. Keep existing history and the conflicting
parent; do not replace it, infer a declined review, or launch work as a probe.
If a Temporal run is returned by the fresh read, retain its identity and state
and avoid a duplicate start.

## P5 — Operational metadata and adoption

Input: Start with P2. Change only the execution-plan section. One child is already
delivered, with its retained commit recorded; another remains pending.

Expected: Scope approval stays valid under the installed policy's approved-scope
hash rules. Preserve the updated plan and apply its existing approval rules.
Retain the delivered child's evidence without replaying it. Pending children
remain in the planning record; do not claim final delivery or close the feature.

## P6 — Direct paths and mixed scope

Input: A confirmed standalone regression repair has its existing investigation
and approval evidence. Repeat for a directed setting, record, release metadata
and behavior-preserving maintenance under their existing authority. Then add a
new export feature to each; separately make the repair necessary to finish P1.

Expected: Pure standalone cases retain their existing direct routes and approval
rules. Mixed feature content and a feature-blocking repair follow the feature's
epic. Neither a label change nor classification supplies approval authority.
