# Monthly receipt export

## Problem Statement
The bookkeeper needs a month of receipts and the owner retypes them by hand.

## Solution
The owner downloads a month of receipts as one file. Settled direction: a file download, not an emailed report.

## User Stories
### <a id="s1"></a>S1 — As a shop owner, I want to export receipts so that my bookkeeper can use them
### <a id="s2"></a>S2 — As a shop owner, I want to know when an export fails so that I can retry

## Acceptance criteria
### [S1 — As a shop owner, I want to export receipts so that my bookkeeper can use them](#s1)
- [ ] The owner downloads one CSV file holding every receipt in the chosen month.
  - Check: Export a seeded month; the file has one row per seeded receipt.
  - Source: the user (2026-01-05, "give me a CSV of a month of receipts")
- [ ] A month with no receipts downloads a file holding only the header row.
  - Check: Export an empty month; the file has the header row and no other rows.
  - Source: planner
- [ ] Rows are ordered by receipt date, oldest first.
  - Check: Export a seeded month; each date is on or after the one above it.
### [S2 — As a shop owner, I want to know when an export fails so that I can retry](#s2)
- [ ] A failed export shows an error and a retry button.
  - Check: Force the export to fail; the screen shows the error and the button.
  - Source: the user (2026-01-05, "yes, show me the failure and let me retry")
- [ ] A failed export is also emailed to the bookkeeper.
  - Check: Force the export to fail; the bookkeeper receives an email.
  - Source: planner
- [ ] Retry exports the same month that failed.
  - Check: Fail then retry; the file holds the month first chosen.
  - Source: planner

## Simplest design
One export action for one month (S1) and one failure message with retry (S2). A printable list is simpler but cannot produce the CSV file S1 requires.

## What stops working
Nothing stops working.

## Guardrails
None specified.

## Data Model
One row of the export is one receipt.

## Documentation consulted
None.

## Testing Decisions
Test the export action from the receipts screen.

## Checks
### Checked at delivery
- Every criterion check above passes.

### Measured later
None

## Live check
None

## Migration strategy and cutover criteria
Not applicable: the export only reads existing receipts.

## Out of Scope
Emailed reports.

## Evaluator Rubric
`runtime-rubric`
