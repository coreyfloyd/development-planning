# Notes tagging

## Problem Statement
Notes users cannot organise what they write.

## Run directions
None specified.

## Approval
- [x] Spec approved by the user, 2026-01-03.

## Acceptance criteria
- [ ] A user can add a tag to a note.
  - Check: tag a note and reopen it.
  - Source: planner
- [ ] A user can find notes by tag.
  - Check: search a tag and see the notes that carry it.
  - Source: planner

## Execution plan

Approved: 2026-01-06

- **Order:** example/notes#71, then example/notes#72, which needs the tags.
- **How many at once:** Every ticket not waiting on another, within machine limits.
- **Approvals needed:** One maintainer review on each pull request (repository policy).
- **Change type:** none
- **Merge rules and waits:** Merges when checks pass after review; no wait (repository policy).
- **Expected pauses:** At example/notes#71 and example/notes#72: merge waits for the maintainer review; length unknown because the policy gives no review turnaround.
- **Run directions:** none
- **Expected finish:** unknown: no durations or comparable work are recorded.
