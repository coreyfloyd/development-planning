# Notes tagging

## Problem Statement
Notes users cannot organise what they write.

## Solution
Notes tagging, delivered in two slices.

## User Stories
### S1 — As a note writer, I want to tag notes and find them by tag so that I can organise them

## Acceptance criteria
### S1
- [ ] A user can add a tag to a note.
  - Check: tag a note, reopen it and see the tag.
  - Source: the user (2026-01-03, "yes, tags on notes")
- [ ] A user can find notes by tag.
  - Check: search a tag and see exactly the notes that carry it.
  - Source: the user (2026-01-03, "and search by tag")

## What stops working
Nothing stops working.

## Checks
### Checked at delivery
- Both acceptance criteria.
### Measured later
None

## Live check
None

## Milestone
None: no repository has an open milestone (approved by the user, 2026-01-03).

## Run directions
Member-specific directions are recorded in the approved member specs; see the execution plan for their combined values.

## Approval
- [x] Spec approved by the user, 2026-01-03.
- [x] Review-round direction approved by the user, 2026-01-05.

## Execution plan

Approved: 2026-01-06

- **Order:** example/notes#51, then example/notes#52, which needs the tags.
- **How many at once:** Every ticket not waiting on another, within machine limits.
- **Approvals needed:** One maintainer review on each pull request (repository policy).
- **Change type:** none
- **Merge rules and waits:** Merges when checks pass after review; no wait (repository policy).
- **Expected pauses:** At example/notes#51 and example/notes#52: merge waits for the maintainer review; length unknown because the policy gives no review turnaround.
- **Run directions:** No more than two review rounds on example/notes#51; no more than two review rounds on example/notes#52 (set by the user, 2026-01-05).
- **Expected finish:** unknown: no durations or comparable work are recorded.

Changes:
- 2026-01-07: Clarified that example/notes#52 needs the tags from example/notes#51; order unchanged.
<!-- end of execution plan -->
