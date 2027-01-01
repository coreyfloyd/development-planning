# Export signed receipts

## Problem Statement
Users cannot keep a receipt they can later show is unchanged.

## Solution
A signed receipt export, with a screen to download it.

## User Stories
### S1 — As a user, I want to download a signed export of a receipt so that I can show it is unchanged

## Acceptance criteria
### S1
- [ ] The app writes a receipt to an export file.
  - Check: export a receipt and find its values in the file.
  - Source: the user (2026-01-03, "export receipts to a file")
- [ ] The export file carries a signature.
  - Check: verify the signature, then change one value and see verification fail.
  - Source: the user (2026-01-03, "and sign it")
- [ ] A user can download the export from a screen.
  - Check: download from the screen and compare it with the exported file.
  - Source: the user (2026-01-03, "a download screen")

## Evaluation seam
Each of the export file, the signature and the download screen is evaluated on its own.

## What stops working
Nothing stops working.

## Checks
### Checked at delivery
- All three acceptance criteria.
### Measured later
None

## Live check
None

## Milestone
None: no repository has an open milestone (approved by the user, 2026-01-03).

## Run directions
None specified.

## Approval
- [x] Spec approved by the user, 2026-01-03.
