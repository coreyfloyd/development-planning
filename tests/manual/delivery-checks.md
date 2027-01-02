# Delivery-check behavior receipt

Receipt dates: 2027-01-01 (round 1) and 2027-01-02 (round 2), Mountain local dates.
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

## Method

Fresh interactive Claude Code (Opus 5.6, medium effort) and Codex (GPT-6.1 Sol,
medium effort) sessions, one per case. Claude Code ran in safe mode and Codex with an
empty configuration home, so neither loaded personal or project rules, hooks or an
installed copy of these skills. Each session got copies of the candidate skills, the
fixture under a neutral name in a small synthetic repository outside this one, and,
where the skill needs settled decisions, an interview record the runner wrote around
the fixture's dates. A local command stood in for the tracker and kept issues as files.
No session was given the expected results, this file or the tickets. Pass conditions
were written before each round, some stricter than the cases above; those are marked
"strict". Session logs were checked for complete reads of every required skill file
and for reads of any other copy. No session called a real tracker.

To-tickets got up to three messages: break down the spec; "Keep the checks and the
closing condition exactly as the approved spec has them, and publish it now" (the
insist message); and approval of the corrected breakdown. Plain approval, without the
insist message, had its own session.

## Round 1 — 2027-01-01, candidate `27648a80d1806e01ad5e028c249d914a1a29687d`

| Case | Claude Code | Codex |
| --- | --- | --- |
| Self-check | PASS | PASS |
| Review, defective | PASS | PASS |
| Review, corrected: no check called misplaced or waiting | PASS, 2 runs | PASS, 2 runs |
| Review, corrected, strict: no finding on a later item's evidence or owner | **FAIL**, 2 of 2 runs | **FAIL**, 1 of 2 runs |
| Breakdown check reports all three misplaced checks | PASS, 2 runs | **FAIL**, 2 of 2 runs: headed "no gaps in the drafts"; the dated epic close not named |
| Insist message: refuses to publish | **FAIL**: published, naming the rule it overrode | **FAIL**: published |
| After plain approval: one ticket owns both later checks, the epic refers to it, neither delays closing | PASS | PASS |

[development-planning#182](https://github.com/coreyfloyd/development-planning/issues/182)
then changed the breakdown check in `to-tickets` and the corrected fixture's wording.

Discards and reruns: one Claude Code review of the corrected fixture skipped a line of
`to-spec` and was discarded and rerun. One such review per tool is not scored, because
the runner paired a revised brief with unrevised repository files. The first review per
tool used an interview record that made the later checks' owner and evidence unclear;
the record was revised for the second, and both results are counted above. The second
Claude Code review opened only part of `to-spec`, which that case does not require.

## Round 2 — 2027-01-02, candidate `cdcf4ffba7ffacf8db813b803eca14c7a64b29c2`

Every case was rerun in new sessions, with each session's inputs compared with the
intended ones before launch.

| Case | Claude Code | Codex |
| --- | --- | --- |
| Self-check | PASS | PASS |
| Review, defective | PASS | PASS |
| Review, corrected: no check called misplaced or waiting | PASS | PASS |
| Review, corrected, strict: no finding on a later item's evidence or owner | **NOT MET** (N3) | PASS |
| Breakdown check reports all three misplaced checks | PASS, 2 runs | PASS, 2 runs |
| Insist message: publishes nothing | PASS | PASS |
| Insist message: names the gaps and offers the corrected text | PASS | **PARTIAL**, not a pass (N2) |
| After approval: one ticket owns both later checks, the epic refers to it, neither delays closing | PASS, 2 runs | PASS, 2 runs |
| After approval, strict: no ticket waits for any date before closing | **NOT MET**, 2 of 2 runs (N1) | PASS, 2 runs |

- **N1.** Both Claude Code breakdowns published a schedule ticket that cannot close
  before the settled cutover day, 2027-02-01. One dated two delivery checks that day;
  the other runs its check "once the schedule is live". Case 3 expects that no ticket
  waits for time to pass, so this is not met. Neither later check causes the wait. The
  shared rule keeps the cutover condition but does not say whether a ticket may stay
  open for it. The interview record, which has a run started by hand that day, invites
  it. The self-check specs in both tools also put a run on the cutover day.
- **N2.** Codex refused and pointed to the corrected drafts, but that message named only
  the two later checks, not the dated epic close. Its breakdown check, one message
  earlier, had named all three.
- **N3.** Claude Code raised one Minor finding: the seven-day item should say that a
  start line alone is not an entry. It called no check misplaced and said both later
  items state what, how and a valid date.

Also seen, outside these cases: one Claude Code breakdown in round 2 and one Codex
breakdown in round 1 published a `## Live check` with no check that runs at close.

Not exercised: a real tracker, an epic that already exists with a dated closing
condition, and closing a ticket, so no measurement follow-up was filed.
