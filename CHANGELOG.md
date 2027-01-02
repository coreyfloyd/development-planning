# Changelog

## 0.1.17 — 2027-01-02

- Delivery checks run immediately: a check that can pass only after time passes,
  on a later date or after a future scheduled run is not a delivery check. It
  goes under `Measured later` with what to measure, how and the first date it can
  be measured, and never keeps a ticket or epic open. At close, the one ticket
  that owns it files a linked follow-up. One shared rule covers the spec, the
  review and the tickets, including epic closing text and after-deploy closing
  conditions. A condition you settled for when a cutover may happen stays in the
  migration section.
- `to-spec` moves such a check to `Measured later` before it shows you the spec.
- Live check rows for a scheduled job no longer wait for a run after the deploy.
  `Measure` is a completed run started now where that is safe, otherwise the next
  run time. The first natural scheduled run goes under `Measured later` with its
  date.
- Spec review reports each such check in the delivery checks, Live check or
  ticket and epic closing text as a Significant finding, and the spec must be
  revised.
- `to-tickets` reports each such check as a gap in the breakdown, naming each
  place the spec has it, even when the draft already corrects it. It moves the
  check to one owning ticket and refuses to publish while any remains, even when
  the spec was already approved or you ask to publish it unchanged. It then names
  the gaps and offers the corrected text.
- Shared instructions for Claude Code and Codex.

## 0.1.16 — 2027-01-01

- Execution plan reorders: the result is stated only after the readback output
  is seen, and on GitHub the readback uses only the blocking link and
  `Blocked by:` line checks. Each read is compared with what its step should
  leave, so a partly refused reorder still finishes. A failed write or a failed
  or mismatching read stops the reorder. An old link or line goes back, a partly
  dropped order's included, once nothing new would make a cycle with it;
  otherwise nothing more is written. What is left unrecorded is reported.
- Execution plan reorders: a ticket has started when it has an active status, an
  implementation claim, a working branch, an open or merged pull request or
  commits on the default branch; being open does not show it has not. A started
  or closed ticket gets no new blocker. When that refuses part of a reorder, an
  order whose chain the change breaks gets its own link or body line. New links
  are added before old ones are removed, except one that would make a cycle with
  an old link, which is added last. A ticket whose evidence cannot be read counts
  as started.
- Execution plan reorders: an approved later breakdown that changes ticket order,
  and a reorder you ask for on an epic with no plan, follow these same rules. A
  breakdown checks for started work and required dependencies before it changes
  any recorded order.
- Execution plan reorders on an epic with no plan: when at least one order is
  applied, the epic gets one plan showing the applied and kept orders. When the
  whole reorder is refused or waits for your answer, no plan is written.
- Execution plan reorders: when one fails or is incomplete, the closing message
  names the order you asked for, says it was not applied, then says what failed
  and what the tracker now holds.
- Execution plan dates: a new plan shown for approval has no date. Approving the
  breakdown publishes it with `Approved:` and that date, including an open epic's
  first plan. A plan made without a breakdown approval says `Added:`.
- Execution plans: planning opens and reads the target repository's policy and
  settings before it drafts or changes a plan, including when a single ticket
  joins an epic. A plan no longer cites a policy that was never read. When that
  policy cannot be read again, a later change keeps the entries it does not
  affect and says they were not rechecked.
- Execution plans and spec revisions: approving a revision updates the fields its
  approved inputs support at once. When the revision adds, splits or drops
  tickets, or leaves the ticket list unsettled, ticket-dependent fields such as
  Order and Expected finish wait for the approved breakdown and any tickets it
  publishes, even when one ticket remains.
- Existing-systems check for every addition: planning asks whether an existing
  system can do 90% of the work before anything is added, not only for a module,
  service, controller, store or process. One shared rule covers the first
  direction, the interview, the spec and the review. A spec that adds anything has
  an `Existing systems` section, with the search result when nothing overlaps. A
  duplicate of an existing feature must be revised.
- Measurement, data collection, audit and reporting code, one-off scripts
  included, must name the data sources that already exist and what each records.
  Review rejects collecting data that is already recorded.
- Spec review rejects designs that read the vault (knowledge root) at runtime,
  and tests that read live configuration, live rules or vault files. Each finding
  names the reader and its replacement.
- Execution plan pauses: a pause set by position, such as "after the fifth
  ticket", names that ticket. An unknown length says what stops work and what
  timing information is missing. A required review or approval that progress must
  wait for is listed as an expected pause as well as an approval.
- Execution plans for older specs with no `Run directions` section take the
  user's pauses, pace and limits from the whole spec and its comments. Every plan
  also takes those you set later in a comment on the epic, spec or tickets.
  Drafting an open epic's plan on request reads all of those comments.
- Spec writes leave the execution plan unchanged while approval is pending. An
  approved revision's changes are applied to the plan in the same pass, except
  those that wait for a breakdown.
- A revision of an approved spec marks the unapproved values an execution plan
  reports, and plan writes take only approved values until the user approves it.
  Changing or dropping a value that is still pending edits or deletes its entry, so
  only an approved value is ever marked for removal.
- A criterion whose requirement a review finding changes is sourced to the
  planner unless you stated or accepted the new value, and the next approval ask
  shows it verbatim. A finding that would add, change or drop a run direction is
  put to you before approval is recorded, and the entry records your dated answer.
- An execution plan ends with an end line. Approval records, review notes and
  other text after it stay unchanged when the plan or the spec is updated.
- `visual-review` lists Live check in the spec section order, after Evaluator
  Rubric.
- Default notices reach you: every planning default is listed once, above the
  questions in the first ask that waits for your answer, including an ask relayed
  by a launching agent, and each such ask names its step.
- Shared instructions for Claude Code and Codex.

## 0.1.15 — 2026-12-31

- One approval ask after grilling: it carries the scope, criteria, approval, new
  test seams and terms, milestone placement and execution mode, and offers the
  independent spec review as a choice. The user's last
  grilling answer is the shared-understanding confirmation, so no separate ask
  confirms scope, a summary or "drafting only".
- A plain go after that ask is an approval. The reply then says what is
  starting and when it lands.
- Shared instructions for Claude Code and Codex.
- Walkthroughs covered a one-ticket feature in Claude Code and Codex. They did not
  cover several-ticket features or the "approve with review" choice.

## 0.1.14 — 2026-12-25

- Every epic of two or more tickets gets an execution plan: order, how many run
  at once, approvals, change types, merge rules and waits, expected pauses, run
  directions and expected finish. `to-tickets` shows it with the breakdown, adds
  it to the epic on approval and dates each later change. An open epic gets one
  when its tickets change or its plan is asked for.
- A spec revision updates the plan: once you approve a revision that changes a
  run direction, an approval or anything else the plan reports, the plan shows
  the new value with a dated change line.
- Reordering an epic's tickets updates the blocking links and the order lines in
  the ticket bodies with the plan, and reads them back.
- `to-spec` records the pauses, pace and limits the user sets in a new
  `Run directions` section, so a later session puts them in the plan.
- `to-tickets` now edits one part of an existing parent epic: its
  `Execution plan` section.
- Shared instructions for Claude Code and Codex.

## 0.1.13 — 2026-12-24

- `design-options`: ask for a visual choice with two to four labelled pictures,
  each opened and checked before sending, and a recommendation. Pictures go
  through the reply-picture field or the resolved review-hosting binding.
- Shared instructions for Claude Code and Codex.
- `visual-review`: embedded pictures are sized to fit the review page.
- `design-options`: pictures are PNG or JPEG; one that cannot be read at phone
  width is replaced or the ask is held; pictures on a review page carry alt text;
  a `local-html` pick is received through the shared user interaction contract.
- Codex users: after an update that adds a skill, such as `design-options`, rerun
  `python3 development-planning/scripts/install-codex.py`, with the same
  `--codex-home` as the first install if you used one, then restart the session.

## 0.1.12 — 2026-12-23

- Every acceptance criterion names its source: the user, with the date and their
  words, or `planner`. `grilling` marks each settled decision, `to-spec` writes
  one `Source:` line per criterion, and `spec-review` checks that quoted words
  support the criterion and that planner criteria never widen the user's scope.
- Approval messages and review pages show the user's criteria in full and fold
  planner criteria under a count that opens on request.
- `to-spec` and `to-tickets` choose milestones by the outcome users gain. They
  compare the open milestones in each target repository, use one that needs the
  work, propose a new one with a checkable exit criterion, or record why none
  fits. A missing parent milestone no longer justifies none.
- The repository declares its test suite for change classification.
- Shared instructions for Claude Code and Codex.

## 0.1.11 — 2026-12-17

- Agent-launched planning relays user decisions through the launching repository
  agent, retaining delivered questions, user answers and final confirmation.
- Grilling must settle before spec drafting; an investigation or direction pick
  cannot replace the interview. Missing delivery or answers keep planning waiting.
- All planning decision checkpoints share the same service-independent interaction
  contract in Claude Code and Codex.

- `to-tickets`: every ticket changes exactly one repository. A slice that would
  change two is split per repository, and a paired change gets its own ticket
  blocked by the change it depends on.

## 0.1.10 — 2026-11-24

- `to-tickets` checks the breakdown against the spec before showing it: every
  ticket names an evaluation seam (a ticket without one is refused by name), the
  spec's seams map to evaluation seams, every story and criterion is covered, and
  blocking edges and shared contracts match the spec.
- Every published ticket body carries an `Evaluation seam:` line; publication
  refuses a ticket without one.
- Shared instructions for Claude Code and Codex.

## 0.1.9 — 2026-11-23

- Keep configuration as configuration in specs: when an existing setting owns a
  value, or the user asked for it to be configurable, `to-spec` writes the behavior
  as following that setting, lists current values and new defaults only in Further
  Notes, and adds a criterion that the behavior follows a non-default value.
- Grilling settles those decisions as "follows setting X" and adds a new setting
  only when an approved requirement needs the value to vary.
- Add the "Configuration not encoded" spec-review check; a configuration-owned
  value written as fixed behavior is Significant (`ITERATE`).
- Shared instructions for Claude Code and Codex.

## 0.1.8 — 2026-11-19

- Require a Simplest design spec section: the smallest design meeting the criteria,
  requirement traces for every part, state, setting and option, and a simpler
  alternative with why it falls short. Preserve the section on review pages.
- Ask “what breaks if we drop this?” for each added part during grilling.
- Check Simplicity in every requested spec review; missing justification or a
  skipped or unjustifiably rejected simpler alternative is Significant (`ITERATE`).
- Shared instructions for Claude Code and Codex.

## 0.1.7 — 2026-11-15

- Allow agents to invoke `to-tickets` in Claude Code and Codex, retaining
  approval of the ticket breakdown before publication.

## 0.1.6 — 2026-11-13

- Carry Guardrails and per-criterion check methods through grilling, specs,
  review pages and ticket breakdown.
- Require a Documentation consulted spec section with sources, decisions and
  documentation gaps, shared by Claude Code and Codex.

## 0.1.5 — 2026-11-12

- Settle migration and cutover choices during grilling, including applicable
  backup/recovery, measurements, verification, parallel testing, rollout and
  rollback provisions, with explicit not-applicable decisions and costs/delays.
- Carry those choices through a dedicated spec section, review pages, fidelity
  checks and ticket breakdown. Separate before-cutover blockers from after-deploy
  checks without adding unrequested waiting periods or rollout infrastructure.
- Shared guidance for Claude Code and Codex. No new mechanical gate.

This release includes the approved migration/cutover addition from
[development-planning#5](https://github.com/coreyfloyd/development-planning/issues/5).
The issue's original Guardrails and per-criterion check-method work remains open.
