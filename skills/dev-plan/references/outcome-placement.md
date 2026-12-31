# Outcome-based milestone placement

Shared by Claude Code and Codex. Apply before publishing a spec (including a
single-ticket spec), and before drafting, reviewing or publishing a breakdown.

## Placement record

First state what the user can do when the epic ships; for one ticket, state what
the user can do when that ticket ships. Inspect open milestones in each target
repository through the resolved tracker. Record their repository-local identities
and exit criteria, and compare the delivery outcome with them. Explain which
outcome this work is required to deliver: related work alone does not qualify.

Choose one disposition per target repository:

- **Existing fit:** use the existing milestone when this work is required for
  its outcome. Record its identity and why that exit criterion needs this work.
- **Distinct new outcome:** if no open milestone fits and this work unlocks a
  distinct outcome, propose a milestone named for that outcome with a verifiable
  exit criterion. Record the comparison and obtain approval before creating it: propose
  it in the spec approval ask and publish the spec without it until then.
  Capture its actual tracker identity after creation; never predict an identity.
- **Reasoned none:** allow “none” only with the delivery outcome, the comparison
  against open milestones, and why no distinct new milestone is warranted written
  out. Never force a milestone just to populate a field.

A missing parent or a parent with no milestone is insufficient evidence either
way. Perform the same outcome comparison; never infer “none” from empty parent
fields. Preserve existing epic membership. A ticket required to complete an
existing epic remains its sub-issue; do not close, replace or rescope that parent.

GitHub milestones are repository-local and are not inherited. Carry the approved
epic milestone to same-repository children. For cross-repository children, inspect
each target repository's open milestones and ask which local milestone applies;
never infer identity or fit from matching titles. Keep required native parent and
blocking links and the resolved tracker's policy and approval gates.

## Review and publication

Show the placement record before the ticket list in breakdown review, and include
it in spec approval for either ticket count. An absent outcome, uninspected target
repository, unsupported fit, unapproved creation or unexplained “none” is a gap.
Fix gaps or obtain the missing decision before publishing tickets; a spec awaiting
approval is published with its proposed milestone named, not created. Recheck placement
after any revision to the approved breakdown.

Publish only approved placement. Read back each published milestone's local
identity and each ticket's milestone and parent relationships; compare them with
the approved record, including an intentional absence. A mismatch or failed
readback is incomplete publication. Do not publish affected dependents until
resolved.

## Regression scenarios

| Case | Evidence | Required disposition |
|---|---|---|
| Existing fit | Users can export signed receipts; an open receipt-export milestone requires signed output. | Use that milestone's repository-local identity because its exit criterion requires this work. |
| Distinct new outcome | Users can restore an archive; open milestones cover search and export, neither requires restore. | Propose “Restore an archive” with exit criterion “A user restores an exported archive and verifies its contents”; create only after approval. |
| Reasoned none | Users get clearer help text; the open restore milestone can ship independently and the wording correction unlocks no distinct delivery outcome. | Record the outcome and comparison and why no distinct new milestone is warranted; choose none. |
| Missing parent | A standalone restore ticket has no parent, or its existing epic has no milestone. | Inspect open milestones and compare the restore outcome; empty parent fields never decide placement. |
