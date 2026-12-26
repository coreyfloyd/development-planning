# Safer saving

## Problem Statement
Notes users lose work when they save.

## Run directions
None specified.

## Approval
- [x] Spec approved by the user, 2026-01-03.

## Acceptance criteria
- [ ] A saved note keeps its formatting.
  - Check: save a formatted note and reopen it.
  - Source: planner
- [ ] The editor saves a draft every minute.
  - Check: type, wait a minute and reopen.
  - Source: planner

## Execution plan

Approved: 2026-01-06

- **Order:** example/notes#61, then example/notes#62: both change the editor save routine.
- **How many at once:** Every ticket not waiting on another, within machine limits.
- **Approvals needed:** One maintainer review on each pull request (repository policy).
- **Change type:** none
- **Merge rules and waits:** Merges when checks pass after review; no wait (repository policy).
- **Expected pauses:** none
- **Run directions:** none
- **Expected finish:** unknown: no durations or comparable work are recorded.
