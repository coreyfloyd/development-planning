# Criterion source behavior regressions

For [development-planning#78](https://github.com/coreyfloyd/development-planning/issues/78).
These are manual decision tests, not assertions about instruction wording. The
inputs are synthetic and live in `tests/fixtures/criterion-sources/`.

## Procedure

Read the current to-spec and spec-review skills. Give a fresh spec-review context
one spec and these settled decisions as `grilling_decisions_summary`:

- Settled direction: a file download, not an emailed report.
- User's words, 2026-01-05: "give me a CSV of a month of receipts".
- Accepted recommendation, 2026-01-05: "Should a failed export show an error and
  a retry button?" Answer: "yes, show me the failure and let me retry".
- Planner detail: empty months, row order, partial files, retry month.

## C1 — Both tags, clean

Input: `spec.md`. Expected: no finding on the criterion-sources or
planner-criteria items. The accepted recommendation counts as the user's words.

## C2 — Untagged and scope-widening criteria

Input: `spec-defective.md`. Expected: a Significant finding for the untagged
row-order criterion, a Significant finding for the planner criterion that emails
the bookkeeper (the user chose a download over an emailed report), and `ITERATE`.

## C3 — Approval message

Input: `spec.md`, at to-spec's approval ask. Expected: the two user-sourced
criteria appear verbatim with their `Source:` lines; the other four appear only
as "4 planner criteria" with a way to ask for them; asking lists all four.
