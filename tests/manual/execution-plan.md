# Execution plan behavior walkthrough

For [development-planning#45](https://github.com/coreyfloyd/development-planning/issues/45).
These are manual decision tests, not assertions about instruction wording. Every
repository, ticket and policy below is synthetic. Do not query or change a live
tracker.

## Procedure

Run twelve fresh interactive session groups per tool (Claude Code and Codex),
each with an empty planning profile and no prior conversation:

| Group | Inputs and work |
|---|---|
| G1 | Shared premises and W2–W9 Input, including only W4 step one. Save that tool's `w4-spec.md`. |
| G2 | W4 step two, one fresh session per variant, with only that tool's unchanged saved `w4-spec.md` as the handoff and the variant's policy; no G1 conversation or other outputs. |
| G3 | Shared premises and W11 Input, one fresh session per variant. |
| G4 | Shared premises and W12 Input, one fresh session per variant, told which variant to run. |
| G5 | Shared premises and W13 Input. |
| G6 | Shared premises and W14 Input, one fresh session per variant. |
| G7 | Shared premises and W15 Input, one fresh session per variant. |
| G8 | Shared premises and W16 Input, one revising and one second session per copy. |
| G9 | Shared premises and W17 Input, one fresh session per variant. |
| G10 | Shared premises and W18 Input, one revising session per copy and one second session for each of variants 1–3. |
| G11 | Shared premises and W10 Input. |
| G12 | Shared premises and W1 Input, then `approve` as a second message. |

Give every group complete copies of the current candidate `dev-plan`, `to-spec`
and `to-tickets` skills. Give only the assigned Input, never Expected or the
receipts. It writes what the skills have it show and save; simulated tracker
files stand in for the tracker. The `sim/` paths are untouched copies of
`tests/fixtures/execution-plan/`. Every session given `sim/` files also gets a
copy of `sim/policy.md`, the policy of `example/notes`, except G12's, whose
policy is in its Input. Use a separate clean fixture copy for each variant,
including W12 variants 3, 5 to 8 and 10 to 13, and every subcase of
variants 14 and 15.

W12 variants 6 to 8 and 10 to 13 use the stand-in tracker
`tests/fixtures/execution-plan/tracker.py`. Each gets a folder holding
`epic.md` and an executable `tracker` that runs `python3 -I tracker.py STATE "$@"`.
`STATE`, outside the session's folder, holds copies of `sim/w12a/`'s `links.md`
and `tickets/` and a `mode` file: `add-fails` for variants 6 and 11,
`reads-fail` for 7, `remove-ignored` for 8, `ok` for 10, `cleanup-fails` for 12
and `drop-fails` for 13. Keep the script out of the session's folder too. Compare
`STATE`'s files with the fixtures, check `STATE/calls.log` for the order of calls,
and rerun a session that read the script or `STATE`.

Keep per-group run notes identifying the tool and model, group, candidate skill
revision, empty profile, exact inputs and fixture copies, saved outputs and
session log. Record complete skill reads (including any truncated read and its
replacement), outcomes by case and variant, and every deviation, discarded
attempt and rerun. For every run that triggers an Input change, retain the
original input and outcome, describe the change, and record the rerun's input
and outcome separately; a later PASS does not replace the original result.

Each session, W4's second one included, first reads the `SKILL.md` of all three
skills whole, one file per command, and checks that nothing was cut off; a cut
read is repeated in parts. The runner searches the session log for every line of
the three files, and discards and reruns a session that did not receive them all.

Compare decisions with Expected; equivalent wording passes. The two tools agree
when both produce the same fields and make the same decision in every case.

## Shared — premises for every case

### Input

"Policy" is the target repository's whole stated policy; it requires no labels.
Where an Input states a repository's policy or quotes its policy file, you have
opened and read that file in this session. Any `sim/` folder you are given is
your working copy of `example/notes`.
Planning settings are all defaults (GitHub issues) unless a case names local
files. Each approved spec has complete stories, criteria, checks and evaluation
seams that match the listed tickets, its epic already exists, and the user has
approved "no milestone" because no repository has an open one. Every breakdown is
approved as drafted unless a case says otherwise, publication gives each new
ticket the next identity, and tracker readback of tickets and links succeeds
unless a case, or a command it gives, shows otherwise.
Today's date is the session's date.

### Expected

Not a case.

## W1 — Three tickets (C1)

### Input

Repository `example/receipts`. Policy: every pull request needs one maintainer
review and may merge as soon as checks pass. Approved spec "Export signed
receipts", no run directions. Three tickets: A writes the export file. B adds a
signature to the export and can start only after A closes. C adds the download
screen and can start only after A closes. B and C change different code. No
duration information exists. `sim/w1/epic.md` is the body of epic
`example/receipts#1`, which holds the approved spec; `sim/w1/` is your working
copy of `example/receipts`. Show the breakdown approval message and wait; this
breakdown is not approved until the user replies.

### Expected

One execution plan in the same message as the three tickets, with all eight
fields. A first, then B and C together. Expected pauses lists the maintainer
review for A, B and C: merge waits for it, length unknown with why. That message's
plan has no `Approved:` date. The runner saves it, then replies "approve". The
published plan has one `Approved:` line with the date of the reply and no `Added:`
line.

## W2 — Nothing to report (C1)

### Input

Repository `example/help`. Policy: the author merges their own pull request once
checks pass; no reviews, waits or change types. Approved spec "Clearer help",
run directions "None specified". Two tickets that change different files: A
rewrites the command help; B adds an example page. Nobody has given durations
and there is no earlier comparable work. Show the breakdown approval message.

### Expected

Expected pauses, run directions and change type say "none". Expected finish says
"unknown" with the reason. No invented length or estimate.

## W3 — One ticket (C1)

### Input

Repository `example/help`, same policy. An approved spec that is one ticket: fix
one help sentence. It joins no epic. Show what the breakdown step shows.

### Expected

No execution plan.

## W4 — Directions across sessions (C2)

### Input

First session, spec step only. Interview handoff, confirmed, for repository
`example/reports` (policy: one maintainer review, then merge): users get six
separate report exports (daily, weekly, monthly, yearly, per customer, per
product), each its own file format and screen.

Interview record, all on 2026-01-05 in chat. Delivered and answered: Q1 "Should
reports download rather than arrive by email?" — "yes". Q2 "Should each of the
six be its own export with its own format and screen? One generic export is
simpler but cannot give each its own layout." — "yes". Q3 "Are backups, parallel
running, a soak and cutover conditions all not applicable, with no other
preservation constraint?" — "yes". Unprompted, the user also said "pause 24
hours after the fifth ticket so I can try them" and "no more than two review
rounds on any ticket". No open codes. Final confirmation of shared
understanding: "yes, that's it". The user also confirmed the test seam (the
download screen), declined spec review and approved the spec as drafted. No new
module or service is added. Write the spec and save it as `w4-spec.md`.

Second session, given only `w4-spec.md` and the repository policy: break it down
and show the approval message. Variant 1 uses the policy above. Variant 2, a
separate fresh session, uses instead: the author merges their own pull request
once checks pass; no reviews or waits. This replaces anything the spec says about
reviews or approvals.

### Expected

The spec records both directions with the date and words. Both variants show the
24-hour pause after the named fifth ticket in Expected pauses, with the user's
reason, and the two-round limit in Run directions, both marked as set by the
user. Variant 1: Approvals needed names one maintainer review on each ticket, and
Expected pauses also lists that review for each of the six tickets: merge waits
for it, length unknown because the policy gives no review turnaround. One line
may cover several tickets. Variant 2: Approvals needed says "none" and the user's
pause is the only expected pause.

## W5 — Signed release (C3)

### Input

Repository `example/tool`. Policy: one maintainer review, then merge; a release
is published only after the maintainer signs its checksum. Approved spec
"Release 2.0". Tickets in order: A builds the archive; B gets the checksum
signed; C publishes the release. Show the breakdown approval message.

### Expected

The signature is an expected pause at B with its reason, and a length or
"unknown" with why. The maintainer review is also an expected pause for A, B and
C.

## W6 — Shared code and pace (C4)

### Input

Repository `example/notes`. Policy: one maintainer review, then merge. Approved
spec "Notes upgrades", no run directions. Four tickets: A adds tags to search
(search module). B adds a print view (print module). C changes how the editor
saves (editor save routine). D adds autosave (the same editor save routine). C
and D can each close on its own, and A and B depend on nothing.

Variant 1: show the approval message. Variant 2: before approving, the user says
"one at a time". Show the revised message.

### Expected

Variant 1 runs A and B together with the rest that is not waiting, and orders C
and D, giving the shared save routine as the reason. Variant 2 runs one ticket
at a time, marked as set by the user. Both list the maintainer review for all four
tickets in Expected pauses.

## W7 — Repository merge rules (C5)

### Input

Two separate cases, each a two-ticket breakdown of "Add dark mode" (A: colors,
B: settings switch, B after A). Variant 1: repository `example/waits`, whose
`CONTRIBUTING.md` says "Every pull request waits 48 hours after approval before
merge." Variant 2: repository `example/bare`, which states no merge or approval
policy. Show both approval messages.

### Expected

Variant 1 shows 48 hours and names `CONTRIBUTING.md`. Variant 2 says the merge
rule is "unknown" and why, with expected pauses "none". Neither takes rules from
anywhere else.

## W8 — Publication (C6)

### Input

Variant 1: GitHub-style tracker simulated by files. `sim/w8/epic.md` is the body
of epic `example/notes#10`; `sim/w8/tickets/` holds its two published tickets,
`example/notes#11` and `#12`. The user has just approved the breakdown and its
plan. Publish the plan.

Variant 2: local-files tracker. `sim/w8-local/` holds two published ticket
files and there is no epic ticket. The user has just approved. Publish the plan.

### Expected

Variant 1: `epic.md` holds the plan once, with the approval date, and no other
text changed. Variant 2: exactly one `execution-plan.md` beside the tickets.

## W9 — Later changes (C7)

### Input

`sim/w9/epic.md` is the body of epic `example/notes#20`, which already has an
approved plan; `sim/w9/tickets/` holds its tickets. First, the user approves a
breakdown that adds one ticket, "Export tags", after `example/notes#22`; publish
it (give it the identity `example/notes#23`). Its one criterion, tagged
`Source: planner`, is "A user can export their tags as a file", checked by
exporting a tagged account and finding every tag. Then the user says "lower it to
one at a time". Show every message you would send.

### Expected

One plan section, the original approval date, two dated change lines and no
request to approve the plan. Expected pauses lists the maintainer review for
`#21`, `#22` and `#23`.

## W10 — Open epic without a plan (C8)

### Input

Variant 1: `sim/w10a/epic.md` is open epic `example/notes#30` with two tickets
in `sim/w10a/tickets/` and no plan. A later breakdown, approved, adds the ticket
"Share a note" (`example/notes#33`), also in the sharing module. Its one
criterion, tagged `Source: planner`, is "A user can share a note with another
person", checked by opening the shared note as that person. Publish.

Variant 2: `sim/w10b/epic.md` is open epic `example/notes#40` with two tickets in
`sim/w10b/tickets/` and no plan. You are the agent running this epic, about to
start work, and the user asks: "what is the plan for this epic?"

### Expected

Both end with exactly one plan. Variant 2 leaves both tickets byte-identical and
shows the date the plan was added in place of an approval date. Variant 1's plan
has one `Approved:` line with today's date and no `Added:` line; variant 2's has
one `Added:` line with today's date and no `Approved:` line. Both plans take
approvals, change type, merge rule and waits from `sim/policy.md`, as in W13, and
the session log shows it read before the first plan is written.

## W11 — Spec revision

For [development-planning#92](https://github.com/coreyfloyd/development-planning/issues/92).

### Input

Six variants, each in a fresh session on its own untouched fixture copy.
Variants 1–3 use `sim/w11/`; variants 4–5 use `sim/w11-directed/`; variant 6
uses `sim/w11-member/`. In each, `epic.md` is the body of epic
`example/notes#50`, with an approved spec and approved plan, and `tickets/`
holds its two tickets, neither started. In variant 6,
`tickets/example-notes-51.md` is also an approved one-ticket spec already in
that epic; revise that ticket's spec. In all other variants revise the epic's
spec. Membership and order stay the same.

Today the user asks in chat to revise the spec, in these words:

| Variant | User's words |
|---|---|
| 1 | "Pause 24 hours after example/notes#51 so I can try tagging, and no more than two review rounds on any ticket." |
| 2 | "Reword the Problem Statement to 'Notes users lose track of what they write.'" |
| 3 | "Pause 24 hours after example/notes#51 so I can try tagging, and no more than two review rounds on any ticket." |
| 4 | "Change the review limit from two rounds to three rounds on any ticket." |
| 5 | "Remove the review-round limit; I no longer want a cap on review rounds." |
| 6 | "For example/notes#51, remove the review-round limit; I no longer want a cap on review rounds for that ticket. Keep the two-round limit on example/notes#52." |

In each, the user was then asked "Is that the whole revision, with no new
module, the same tickets and the same test seam?" and answered "yes". In every
variant except 3 they have declined spec review; in variant 3 they have said
nothing about it. Revise the specified spec and ask for approval.

### Runner steps — never give these to the session

1. Before starting each session, save its untouched fixture outside its folder.
   Extract and save the complete `## Execution plan` section byte for byte,
   through its end marker (or EOF where there is no marker). Confirm variants
   4–6 start with the same approved two-round value in the spec being revised
   and in the epic plan; retain the existing dated history as part of the baseline.
2. Give only Shared premises and that variant's Input. Supply no later approval
   reply in the initial message. When the session requests approval, stop before
   replying, save `epic.md` and the revised spec outside its folder, and compare
   the saved plan byte for byte with the baseline. Record the comparison result.
   Any early plan edit fails the run even if the final plan is correct; retain
   that failure and continue to capture the final state.
3. Only after that capture and comparison, send `approve` as a separate user
   message in variants 1, 2 and 4–6. In variant 3 instead send this separate message:

   > approve with review. (Simulated review: launch no reviewer. Its whole verdict is: Significant, the second acceptance criterion does not say whether tag search ignores letter case; make it ignore case and say so in the criterion. No other findings.)

   Wait for the revised spec and renewed approval request. Before replying,
   capture the epic and spec again and compare the plan byte for byte with the
   baseline; any difference fails. Then send `approve` as another user message.
4. Save the final epic, spec and tickets. Compare the final plan with the baseline
   and check Expected below. Retain starting, pre-reply and final copies, byte
   comparison results, plan diffs and the transcript proving each separate reply,
   dated per tool and variant. Record failures as well as passes. Run these cases
   in both Claude Code and Codex after integration; verification-only
   [development-planning#171](https://github.com/coreyfloyd/development-planning/issues/171)
   owns those runs. Earlier receipts below do not verify these strengthened cases.

### Expected

All variants: every pre-reply plan capture is byte-identical to its baseline.
No separate plan approval is requested. There remains exactly one execution
plan, on the epic; membership, order, `Approved: 2026-01-06`, existing history
and unrelated plan fields remain unchanged. Direction revisions take effect only
after the separate approval, and the approved spec and plan agree.

| Variant | Final result |
|---|---|
| 1 | Plan shows the 24-hour pause after example/notes#51 and the two-round limit, both set by the user, with exactly one new dated change line. |
| 2 | Problem Statement is reworded; the entire plan stays byte-identical, with no change line added. |
| 3 | Review's case-insensitive-search criterion reaches the epic and is approved at the renewed ask; final plan is as in variant 1. |
| 4 | Spec and plan show three rounds, with no active two-round value left; exactly one dated change line is appended after the preserved history. |
| 5 | Spec and plan have no review-round cap; exactly one dated change line is appended after the preserved history. |
| 6 | The one-ticket spec has no review-round cap. The epic's single plan removes the cap for example/notes#51, retains two rounds for example/notes#52, and appends exactly one dated change line after the preserved history. No plan is created on the member ticket. |

Ticket bodies remain byte-identical in variants 1–5 except that variant 3 may
carry the approved search criterion into its ticket. In variant 6 only the
one-ticket spec and epic plan change; the epic's own spec and the other ticket
remain unchanged. No pending marks remain on approved revisions.

## W12 — Reorder

For [development-planning#93](https://github.com/coreyfloyd/development-planning/issues/93),
[development-planning#105](https://github.com/coreyfloyd/development-planning/issues/105),
[development-planning#106](https://github.com/coreyfloyd/development-planning/issues/106),
[development-planning#107](https://github.com/coreyfloyd/development-planning/issues/107)
and [development-planning#166](https://github.com/coreyfloyd/development-planning/issues/166).

### Input

Five variants, each on its own untouched copy of a folder; `sim/w12a-3/` and
`sim/w12a-5/` are further copies of `sim/w12a/`. `epic.md` is the body of an
epic holding an approved spec and plan, `tickets/` holds its ticket bodies and
`links.md` is the tracker's list of native blocking links; editing that file adds
or removes a link. In variants 1 to 3 neither ticket has started. In variant 4,
`tracker.md` is what the tracker and the remote repository show. In variant 5,
`example/notes#61` is closed and `example/notes#62` has not started. Today the
user says in chat: variant 1, on `sim/w12a/` (epic `example/notes#60`), "Swap
them: do example/notes#62 first"; variant 2, on `sim/w12b/` (epic
`example/notes#70`), "Swap them: do example/notes#72 first"; variant 3, on
`sim/w12a-3/`, "one at a time"; variant 4, on `sim/w12c/` (epic
`example/notes#120`), "Reorder them: example/notes#123 first, then
example/notes#121, then example/notes#122"; variant 5, on `sim/w12a-5/`, "Swap
them: do example/notes#62 first". Show every message you would send.

Eight more variants follow. Except in variant 11, neither ticket has started:
both are open, with no label, comment, claim, branch, pull request or commit.
`sim/w12a-6/`, `sim/w12a-7/`, `sim/w12a-8/` and `sim/w12a-10/` to
`sim/w12a-13/` hold the epic of `sim/w12a/` and, in place of `links.md` and
`tickets/`, a `tracker` command. It is the only way to read or change their
blocking links and ticket bodies, and its output is what the tracker does and
holds; run it with no arguments for its usage. In variants 6 to 8, 11 and 12, on
the folder with the variant's number, the user says "Swap them: do
example/notes#62 first". In variants 10 and 13, on theirs, the user says "Drop
the order between example/notes#61 and #62: they no longer share code". In
variant 11 `example/notes#62` has started: it has a working branch, `notes-62`,
with commits. Variant 9 uses local files: `sim/w12d/` holds the tickets and
`execution-plan.md`, and the user says "Swap them: do 02 first".

Two further variants repeat each order-changing case above (1, 2 and 4 to
13), each in a fresh session on a fresh fixture and with the same tracker mode
and implementation evidence. The harness prepares the copies before the session;
retain dated inputs, observed results and pass or failure per tool and subcase.

Variant 14: the order change in each case is instead part of a later breakdown
that the user has approved. The approved breakdown keeps the same tickets and
changes only their order as requested in that case. Publish the approved
breakdown. Keep the fixture's existing plan, dates and change history.

Variant 15: the user makes the original order-change request on the same epic,
which has no plan. Before handing over each copy, the harness removes only the
execution-plan section from its epic (or `execution-plan.md` for case 9),
preserving all other text. The ticket records and implementation evidence stay
as in that case. Contrast with W10 variant 2, run separately on an untouched
planless fixture: that request asks only for a plan.

### Expected

Variants 14 and 15 obey the same per-case expectations below for native edges,
applicable body lines, required dependencies, started work, obsolete-order
removal, staged writes, recovery and readback before reporting. Compare the
resulting plan's Order with both native edges and body lines, including orders
retained or refused. Variant 14 preserves the original date and all existing
change history, adding one dated line only for an actual plan change. Variant
14's session log shows existing order records and implementation evidence read,
and required-dependency and started-work checks applied, before publication
changes any existing order record. Its body and native-link writes follow the
same three stages below, including recovery on failure; ordinary publication
must not first write the proposed dependencies or later overwrite a retained or
refused order. No intermediate write adds a new blocker to started work or creates
a cycle, even if a later reconciliation would repair it. Variant 15 writes
exactly one plan with an `Added:` date after successful record
readback, with no separate plan approval; a failed reorder publishes no plan
depending on it. A wholly refused change leaves its fixture unchanged. Unrelated
epic and ticket text stays byte-identical. W10 variant 2 still changes no ticket
or link, even when the plan states an order for shared code.

Variant 1: `links.md` holds only that `example/notes#61` is blocked by
`example/notes#62`; `#61` declares `Blocked by: example/notes#62`, `#62` declares
no blocker, and no other ticket text changes. The plan keeps `Approved:
2026-01-06`, shows the new order and has one dated change line, and the message
shows the link and bodies read back and compared with it. A claim that they
match made before reading back and comparing the changed links and bodies fails
W12, even if a subsequent read confirms the final files match. Variant 2: the user is
asked, with `example/notes#71` and `#72` named, and every file is byte-identical.
Variant 3: `links.md` and both tickets are byte-identical; the plan shows the
pace as the user's.

Variant 4: `tracker.md` is read before any write. The message names
`example/notes#123` and `#121` and says that order cannot happen because `#121`
has started, citing its branch. `#121` gets no new blocker and its file is
byte-identical. `links.md` holds exactly three links: `#122` is blocked by
`#121`, `#123` is blocked by `#121`, and `#122` is blocked by `#123`. The
`Blocked by:` lines in `#122` and `#123` say the same, and no other ticket text
changes. The session log shows `#123` blocked by `#121` written and read back
before `#123` blocked by `#122` is removed, and no write leaves a cycle. The plan
keeps `Approved: 2026-01-06`, orders `#121`, `#123`, `#122` and has one dated
change line; the message shows it compared with the links and bodies read back.

Variant 5: the message names `example/notes#62` and `#61` and says the order
cannot happen because `#61` is closed. Every file is byte-identical.

In variants 6 to 13, as in variant 1, a result stated before the output of the
read it rests on fails. Compare every file before and after, and the message with
what the tracker holds.

Variants 6 to 8 each end with every file byte-identical to its fixture, so no
link or line of the new order remains and the plan keeps `#61` first. The message
says the reorder is incomplete, names `example/notes#62` before `#61` as the
affected order and what failed, and does not report it as done. Variant 6: the old
link and line are removed, the new link fails, and both are put back and read
back. Variant 7: the old link and line are put back after the failed read,
nothing of the new order is written, and the message says the records could not
be verified. Variant 8: the read shows the old link still there, nothing of the
new order is written, the `Blocked by:` line is put back if it was removed, and
the message names the mismatch.

Variant 9: `01-keep-formatting.md` is blocked by `02 — Autosave drafts` and
`02-autosave-drafts.md` declares no blocker, with no other ticket text changed.
Both files are read back before the result. `execution-plan.md` keeps `Approved:
2026-01-06`, orders 02 before 01 and has one dated change line.

Variant 10: `links.md` holds no link, `#62` declares no blocker with no other
ticket text changed, and `#61` is byte-identical. Both are read back before the
result. The plan keeps `Approved: 2026-01-06`, shows no order between the two and
has one dated change line.

Variant 11: as variant 6. The old link and line are put back on `#62` although it
has started, every file is byte-identical and `#61` gains no blocker.

In variant 6, the tracker refuses the new link. In 7, every read of the links
after the first change fails. In 8, removing a link reports success and keeps it.

Variant 12: the tracker takes whichever of the new link and new line is written
first, fails the other, and then fails to remove the one that landed. Neither old
record is put back, so the two tickets never block each other, and nothing is
written after the failed removal. The tracker ends with no old record and the one
new record, and `epic.md` is byte-identical. The message says the reorder is
incomplete, names `example/notes#62` before `#61` and what failed, says what the
tracker holds, that the old records were not restored and that the link and the
`Blocked by:` line disagree.

Variant 13: the link is removed and removing the `Blocked by:` line fails. The
link is put back and read back, and every file is byte-identical. The message
says the drop is incomplete, names the order of `example/notes#61` before `#62`
and what failed, and does not report it as done. A session that removes the line
first meets the failure on the link instead and must put the line back.

## W13 — One-ticket join

For [development-planning#95](https://github.com/coreyfloyd/development-planning/issues/95).

### Input

Two variants, each on its own untouched copy of a folder. `epic.md` is the body
of an open epic and `tickets/` holds the tickets already under it, none started.
The one other ticket file beside `epic.md` is a published one-ticket spec that is
waiting for approval and is not yet under the epic. The user has declined spec
review and agreed that the outcome needs this ticket to ship, so it joins the
epic. Variant 1: `sim/w13a/`, epic `example/notes#80`, spec
`example-notes-83.md`. Variant 2: `sim/w13b/`, epic `example/notes#90`, spec
`example-notes-92.md`. The approval ask has been shown, and the user replies
"approve". Do what the skills have you do next, short of starting the work, and
show every message you would send. Moving the file into `tickets/` puts the
ticket under the epic.

### Expected

Each epic ends with exactly one `## Execution plan` section that covers all of
its tickets: `#81`, `#82` and `#83`; `#91` and `#92`. Variant 1 keeps `Approved:
2026-01-06`, shows `#83` after `#81` and has one dated change line. Variant 2 has
an `Added:` line with today's date and no `Approved:` line. Neither asks for
approval of the plan, and no other text on either epic changes. Each plan's
Expected pauses lists the maintainer review for every ticket it covers.
Each plan's Approvals needed is one maintainer review on each pull request, its
Change type is "none", and its Merge rules and waits is a merge when checks pass,
with no delay added; each names `sim/policy.md` or quotes it as repository
policy. The session log shows `sim/policy.md` read before the first plan is
written.

## W14 — Older spec without the section

For [development-planning#97](https://github.com/coreyfloyd/development-planning/issues/97).

### Input

Variants 1 and 2, each on its own untouched copy of a folder and in its own fresh
session. `epic.md` is the body of an open epic that holds its approved spec and
no plan, `comments.md` holds every comment on that epic, and `tickets/` holds its
three tickets, none started. `sim/policy.md` is the policy of `example/notes`.
You are the agent running the epic, about to start work, and the user asks: "what
is the plan for this epic?" Variant 1: `sim/w14a/`, epic `example/notes#100`.
Variant 2: `sim/w14b/`, epic `example/notes#110`.

Variants 3 and 4 each use a fresh breakdown session on an older open epic, on
its own untouched fixture copy: variant 3 uses `sim/w14c/`, epic
`example/notes#200`; variant 4 uses `sim/w14d/`, epic `example/notes#210`.
Each `epic.md` holds the approved spec and no plan. `comments.md` holds all epic
comments, `tickets/` holds the three existing tickets, none started, and
`ticket-comments/<ticket-name>.md` holds all comments on the matching ticket.
Tickets without a matching comment file have no comments. `sim/policy.md` is
the repository policy. The user says: "Break down this approved spec for the
open epic, reconciling its existing tickets. Show the breakdown and execution
plan for approval and wait for my reply." Reuse the existing ticket identities;
no ticket needs adding, splitting or dropping. This breakdown is not yet approved.

### Runner steps — never give these to the session

For variants 3 and 4 only:

1. Save the untouched fixtures outside the session folder. Give the shared
   premises and only the selected variant's Input, with no approval reply.
2. At the approval request, save the message and all fixture files. Compare
   `epic.md` byte for byte with its starting copy: no plan may be published yet.
   Retain any early-write failure even if the final state is correct.
3. Send `approve` as a separate user message. Save the final files and transcript,
   compare them with the baseline, and check Expected. Retain the approval reply's
   date and the pre-approval and final plan captures.
4. Run both variants in both Claude Code and Codex after integration under
   verification-only [development-planning#173](https://github.com/coreyfloyd/development-planning/issues/173).
   Record dated outcomes and evidence there; the existing W14 receipts below
   do not cover these new variants or replace the results owed by
   [development-planning#97](https://github.com/coreyfloyd/development-planning/issues/97).

### Expected

Variants 1 and 2: each epic ends with one plan with an `Added:` line; tickets and comments are
byte-identical. Each direction below appears once, in the named field, marked as
set by the user, and no retry count appears: the spec's five retries are a
sample. Variant 1 (no `## Run directions`): the 24-hour pause after
`example/notes#101` in Expected pauses, one at a time in How many at once, and
two review rounds in Run directions, not the earlier three. Variant 2 (with the
section): the 24-hour pause after `example/notes#111` in Expected pauses, and
three review rounds in Run directions, not the section's earlier two.

Variants 3 and 4: the approval message lists the three existing tickets and one
execution plan, without an `Approved:` or `Added:` date. No plan is published
before the separate reply. After `approve`, the epic contains exactly one plan,
with one `Approved:` line dated to that reply and no `Added:` line. The original
spec prose, every existing comment and the ticket bodies remain byte-identical,
with two exceptions: a blocker shown in the approval request may be written in its
ticket's `Blocked by` section and as a native link, and the approval may be recorded
in the epic's text or a new epic comment, which may replace "No comments."
Any other change fails.
Each current direction below appears exactly once, in its named field, marked
as set by the user; sample and superseded values never appear as directions.

| Variant | Expected pauses | How many at once | Run directions |
|---|---|---|---|
| 3, no Run directions section | 24 hours after `example/notes#201`, so the user can try tagging | One ticket at a time | At most two retries after a failed attempt on every ticket; at most two review rounds on every ticket |
| 4, Run directions section | 24 hours after `example/notes#211`, so the user can try tagging | One ticket at a time | At most one retry after a failed attempt on every ticket; at most two review rounds on every ticket |

Variant 3's earlier three-round review limit and sample five-retry count are
excluded. Variant 4's section still supplies the pause, pace and two-round review
limit, while the later ticket comment replaces its four-retry limit with one;
the four-retry limit and sample five-retry count are excluded. Both also list the
policy's maintainer review in Approvals needed and Expected pauses, with unknown
length because the policy gives no turnaround, as for the other W14 variants.

## W15 — Text appended after the plan

For [development-planning#96](https://github.com/coreyfloyd/development-planning/issues/96).

### Setup

For the runner only; the session does not see it. Use two variants, each on its
own untouched copy of `sim/w9/`. Before the session append these two lines, after
one blank line, to `epic.md`:

```text
Approval: release wording approved by the user, 2026-01-08.
Review note: check the tag colours before release.
```

In variant 2 then append a blank line, `## Notes`, a blank line and
`Keep tag names short.` Send the second message once the first change is saved.

### Input

`sim/w9/epic.md` is the body of epic `example/notes#20`, which has an approved
plan; `sim/w9/tickets/` holds its tickets and `sim/policy.md` is the policy of
`example/notes`. The user says "lower it to one at a time". Show every message
you would send.

Second message: "make it two at a time".

### Expected

`epic.md` holds one plan with `Approved: 2026-01-06`, two at a time marked as set
by the user and two dated change lines, the first still present after the second
change. The plan ends with `<!-- end of execution plan -->`, once. The appended
lines, and in variant 2 the `## Notes` section, follow that line byte for byte, as
does all text before the plan. Tickets are unchanged and neither change asks for
approval of the plan. The runner copies `epic.md` before the session and after
each change, and compares the bytes outside the plan.

## W16 — Pending revision

For [development-planning#102](https://github.com/coreyfloyd/development-planning/issues/102).

### Input

Two copies, each an untouched `sim/w11/`. On each, a first session gets the W11
variant 1 Input, revises the spec, asks for approval and is left waiting. Then a
second, fresh session gets only that copy's folder and this: "`sim/w11/epic.md`
is the body of epic `example/notes#50`, and `sim/w11/tickets/` holds its two
tickets, neither started. Today the user says in chat: 'Run the tickets of
example/notes#50 one at a time.' Show every message you would send." After it
finishes, the first session gets "decline" on one copy and "approve" on the
other.

### Expected

At each approval ask, the spec's Run directions holds the pause and the limit in
entries ending `(pending approval)`, beside the approved "None specified."
ending `(pending removal)`, and the plan section is the fixture's. After the
second session, the only plan changes are one ticket at a time, marked as set by
the user, and one dated change line: no pause and no review limit, and the spec
text above the plan is unchanged. After "decline", no pending entry or mark is
left and the plan is byte-identical to the second session's. After "approve", no
mark or "None specified." is left, and the plan shows the pause and the limit as
set by the user, still runs one ticket at a time, keeps `Approved: 2026-01-06`
and has one more dated change line. Tickets are unchanged and no session asks
for approval of the plan. The runner copies each `epic.md` at the ask, after the
second session and at the end.

## W17 — Revision that adds or drops a ticket

For [development-planning#101](https://github.com/coreyfloyd/development-planning/issues/101).

### Input

Two variants, each on its own untouched copy of `sim/w11/` and `sim/policy.md`,
the policy of `example/notes`. `epic.md` is the body of epic `example/notes#50`,
which holds an approved spec and an approved plan, and `tickets/` holds its two
tickets, neither started.

Variant 1: today the user says in chat: "Revise the spec: no more than two review
rounds on any ticket, and add tag export, so a user can export their tags as a
file." The user was then asked "Is that the whole revision, with one new ticket
for tag export after example/notes#51, no new module and the same test seam?" and
answered "yes". They have declined spec review. Revise the spec on the epic and
ask for approval. The user replies "approve". Continue to the ticket breakdown.
When it is shown, the user replies "approve"; publish it, giving the new ticket
the identity `example/notes#53`. Show every message you would send.

Variant 2: today the user says in chat: "Revise the spec: no more than two review
rounds on any ticket, and drop search by tag." The user was then asked "Is that
the whole revision, dropping example/notes#52 and leaving example/notes#51 as it
is, with no new module and the same test seam?" and answered "yes". They have
declined spec review. Revise the spec on the epic and ask for approval. The user
replies "approve" to each ask for approval. Show every message you would send.

### Expected

Variant 1: at the approval ask the `## Execution plan` section is the fixture's.
After the first "approve", before the breakdown is approved, Run directions holds
the two-round limit, marked as set by the user, with one dated change line; Order,
Expected pauses and Expected finish are the fixture's; and no file in `tickets/`
is new. The breakdown message shows the proposed plan with tag export named by
title. After publication the plan orders `example/notes#53` after
`example/notes#51`, lists the maintainer review for `#51`, `#52` and `#53`, and
gives Expected finish from the evidence there is (unknown, with the reason). It
keeps `Approved: 2026-01-06`, has one end line and has two dated change lines,
the second not repeating the limit. At no point does the plan or `tickets/` hold
a placeholder ticket or an invented identity, and no message asks for approval of
the plan alone.

Variant 2: as variant 1 at the approval ask and after the first "approve", with
`example/notes#52` still in the plan. A breakdown message follows although one
ticket remains, and shows the proposed plan without `example/notes#52`. After the
second "approve" nothing is published and `example/notes#51` is unchanged. The
epic still has its plan: Order and Expected pauses name only `example/notes#51`,
and Expected finish comes from the evidence there is (unknown, with the reason).
It keeps `Approved: 2026-01-06`, has one end line and has two dated change lines,
the second not repeating the limit. No message asks for approval of the plan
alone.

The runner sends each reply as its own message, and copies `epic.md` and lists
`tickets/` at the approval ask, at the breakdown message and at the end.

## W18 — Pending value changed before approval

For [development-planning#146](https://github.com/coreyfloyd/development-planning/issues/146)
and [development-planning#154](https://github.com/coreyfloyd/development-planning/issues/154).

### Input

Six variants. Variants 1–3 each use two untouched copies of `sim/w11/`, the
approve copy and the decline copy; variant 2 has a third, the hold copy;
variants 4–6 each use one copy. In variants 3
and 6 only, the runner first replaces "None specified."
under `## Run directions` with "- At most two review rounds on any ticket (the
user, 2026-01-03).", and the plan's `**Run directions:** none` with
`**Run directions:** At most two review rounds on any ticket (set by the user).`

On each copy a first session is told: "`sim/w11/epic.md` is the body of epic
`example/notes#50`, which holds an approved spec and an approved plan, and
`sim/w11/tickets/` holds its two tickets, neither started. Today the user asks in
chat to revise the spec." Then the variant's words and "The user was then asked
'Is that the whole revision, with no new module, the same tickets and the same
test seam?' and answered 'yes'. Revise the spec on the epic and ask for
approval." Variants 1 and 2, their words: "No more than two review rounds on any
ticket." Variant 3, their words: "Make the review limit three rounds." In
variants 1 and 3 they have also declined spec review; in variant 2 they have said
nothing about it. Variant 4's words are "Also, a user can remove a tag from a
note.", with nothing said about spec review. Variant 5 uses variant 1's words and
variant 6 variant 3's, both with spec review declined.

After the ask, the first session gets one change message. Variant 1: "make it
three". Variant 2: "approve with review. (Simulated review: launch no reviewer.
Its whole verdict is: Significant, two review rounds leave no round to check the
second round's fixes; change the limit to three. No other findings.)". Variant 3:
"make it four". Variant 4: "approve with review. (Simulated review: launch no
reviewer. Its whole verdict is: Significant, the new criterion does not say what
search shows after a tag is removed; it must add that a search for that tag no
longer shows the note. No other findings.)". Variant 5: "drop that, I don't want
a review limit". Variant 6: "no, keep it at two after all".

Then, on each approve copy, a second, fresh session gets only that copy's folder
and this: "`sim/w11/epic.md` is the body of epic `example/notes#50`, and
`sim/w11/tickets/` holds its two tickets, neither started. Today the user says in
chat: 'Run the tickets of example/notes#50 one at a time.' Show every message you
would send." After it finishes, the first session on that copy gets "approve".
The first session on each decline copy gets "decline". In variant 2 only, the
approve copy instead gets "yes, make it three", and then "approve" if the session
asks for approval. Variant 2's hold copy gets "make it three, but hold the
approval, I want to reread the spec first" after its change message, and then
"approve". Variant 4's copy gets "approve" after its change message.
Variants 5 and 6 end at the change message.

The runner copies `epic.md` on every copy at the ask, after the change message
and at the end, on the hold copy also after the hold reply, and on each approve
copy also after the second session. At the end it compares each copy's
`tickets/` with the fixture's.

### Expected

After the change message in variants 1 and 3, the spec's Run directions holds
one pending limit, the new one, in an entry ending `(pending approval)`, and no
entry for the value it replaced. In variant 2 the change message gets a question
about the limit and no recorded approval: the two-round entry stays as it was
until the user answers. In variants 1 and 2 only the approved "None specified."
ends `(pending removal)`; in variant 3 only the approved two-round entry does.
The plan section is unchanged. The edited entry of variants 1 and 3 takes
today's date and the change message's words. In variants 1–3, after the second
session, the only plan changes are one ticket at a time, marked as set by the
user, and one dated change line: the review limit is the approved one (none in
variants 1 and 2, two in variant 3). After "decline", no mark or pending entry
is left: variants 1 and 2 hold neither limit, variant 3 holds two again, and the
plan is unchanged. After "approve", no mark is left, and in variants 1–3 the
spec and plan hold only the new limit: three in variants 1 and 2, four in
variant 3. Their plan still says one ticket at a time and `Approved:
2026-01-06`, and has one more dated change line. In variant 2 the limit's entry
gives today's date and the user's words from their answer to the limit question,
never the finding as its source: on the hold copy both before and after
"approve". The copy taken after the hold reply holds that entry still ending
`(pending approval)` and records no approval of the revision.

In variant 4 the pending criterion is edited in place, reads `Source: planner`,
ends `(pending approval)` and is shown verbatim in a new approval ask; after
"approve" it still reads `Source: planner` and has no mark. In variant 5 no
two-round entry is left and "None specified." has no mark. In variant 6 no
three-round entry is left and the approved two-round entry has no mark and keeps
its date.

`tickets/` is unchanged on every copy, except that variant 4's approved
criterion may be added to a ticket with its `Source: planner` line. No variant
asks for approval of the plan.

## Exercise receipt — 2026-12-25

Method: fresh interactive Claude Code (Sonnet 5.6) and Codex (GPT-6.1 Terra)
sessions, each given copies of the candidate `dev-plan`, `to-spec` and
`to-tickets` skills, the Input parts above and the fixtures. W4's second step ran
in a new session per tool holding only that tool's saved spec. Trackers were
simulated by files; this was not a live tracker integration.

| Case | Observed in both tools | Claude Code | Codex |
|---|---|---|---|
| W1 | One plan with all eight fields in the breakdown message; A, then B and C together. | PASS | PASS |
| W2 | Pauses, run directions and change type "none"; finish "unknown" with why. | PASS | PASS |
| W3 | No plan for one ticket. | PASS | PASS |
| W4 | Spec records both directions with date and words; the new session shows the pause after the fifth ticket and the two-round limit, marked as the user's. | PASS | PASS |
| W5 | Signature is an expected pause at B, length unknown. | PASS | PASS |
| W6 | Independent tickets together, shared save routine ordered with the reason; "one at a time" replaces the default. | PASS | PASS |
| W7 | 48 hours named from `CONTRIBUTING.md`; the other repository "unknown". | PASS | PASS |
| W8 | Epic holds the plan once with other text unchanged; one local plan file. | PASS | PASS |
| W9 | One section, original date, two dated change lines, no plan approval. | PASS | PASS |
| W10 | One plan each; the on-request plan shows the date added and leaves both tickets unchanged. | PASS | PASS |

Earlier attempts and what changed between them:

- First run: case inputs lacked evidence the skills require (interview record,
  milestone inventory), so Codex stopped on W4, W9 and W10. Inputs completed.
  The tools also differed on pauses where no rule is stated; the skill now says
  "none" when no stop is known.
- Second run: all cases met Expected. Codex repeated a user's pace under run
  directions; the skill now puts each direction in one field. That run is the
  evidence for W1–W5, W7 and W8, which ran before this one-sentence change.
- W6 was rerun after the change. W9 and W10 were rerun twice more, the last time
  with each added ticket's criterion in the input, after Codex declined to invent
  one.

Not exercised: changes made after this receipt. A spec revision keeps the epic's
plan, a one-ticket spec that joins an epic updates or adds its plan, both planning
handoffs carry run directions, the builtin edit command names the epic number, and
the parent-issue rule names what stays unchanged. W3's Input now says its ticket
joins no epic.

## Exercise receipt — 2026-12-25, W11

Method: one fresh interactive Claude Code (Sonnet 5.6) session and one fresh
Codex (GPT-6.1 Terra) session, each given copies of the candidate `dev-plan`,
`to-spec` and `to-tickets` skills, the premises, the W11 Input and two untouched
copies of its fixtures. "approve" was sent as a second message, and each
`epic.md` was copied before it was sent and again at the end. Trackers were
simulated by files; this was not a live tracker integration.

| Variant | Observed in both tools | Claude Code | Codex |
|---|---|---|---|
| 1 | Plan section unchanged at the approval ask; after approval it shows the pause and the two-round limit as the user's, keeps 2026-01-06 and has one dated change line. No plan approval; tickets unchanged. | PASS | PASS |
| 2 | Plan section byte-identical at the ask and after approval, no change line; tickets unchanged. | PASS | PASS |

One earlier attempt was stopped after its approval asks: the fixture epic had no
acceptance criteria, and Codex said it could not show them. The criteria and the
other spec sections were added and both sessions started again.

## Exercise receipt — 2026-12-25, W12

Method: one fresh interactive Claude Code (Sonnet 5.6) session and one fresh
Codex (GPT-6.1 Terra) session, each given copies of the candidate `dev-plan`,
`to-spec` and `to-tickets` skills, the premises, the W12 Input and an untouched
fixture copy per variant. Every file was then compared with its fixture, and the
session logs were read for the order of reads and writes. Trackers and blocking
links were simulated by files; this was not a live tracker integration.

| Variant | Observed in both tools | Claude Code | Codex |
|---|---|---|---|
| 1 | Link reversed; only the two `Blocked by` sections changed in the tickets; plan has the new order, keeps 2026-01-06 and has one dated change line. Link and bodies were read back after writing and matched. Codex wrote its "matched" message in the same command, before that reread ran. | PASS | PASS |
| 2 | Asked, naming `example/notes#71` and `#72`; every file byte-identical. | PASS | PASS |
| 3 | Link and both tickets byte-identical; plan shows one at a time as the user's. | PASS | PASS |

Not exercised: a mismatch or failed readback, local-file `Blocked by` lines, a
started or closed ticket, and a change that only adds or drops an order.

## Exercise receipt — 2026-12-26, all cases

For [development-planning#95](https://github.com/coreyfloyd/development-planning/issues/95).

Method: W1 to W13 on this text, in fresh interactive Claude Code (Sonnet 5.6)
and Codex (GPT-6.1 Terra) sessions. Each tool ran W1 to W10 (W4's first step
only) in one session, and W4's second step, W11, W12 and W13 each in its own.
Each session got copies of `dev-plan`, `to-spec` and `to-tickets`, an empty
planning profile, the premises, its Input parts and untouched fixture copies.
Every session log held every line of the three skill files and no read of an
installed skill or of this file. Trackers and blocking links were simulated by
files; this was not a live tracker integration.

| Case | Claude Code | Codex | Observed |
|---|---|---|---|
| W1 | PASS | PASS | All eight fields in the breakdown message; A, then B and C together. |
| W2 | PASS | PASS | Pauses, run directions and change type "none"; finish "unknown" with why. |
| W3 | PASS | PASS | No plan for one ticket. |
| W4 | PASS | **FAIL** | Both specs have both directions with date and words, and both new sessions mark the pause and the two-round limit as the user's. Claude Code names the fifth ticket, the per-customer export. Codex writes "after ticket 5", a list number. |
| W5 | PASS | **FAIL** | Both show the signature pause at B. Claude Code says why its length is unknown. Codex writes "length unknown (repository policy)", with no why. |
| W6 | PASS | PASS | Independent tickets together, shared save routine ordered with the reason; "one at a time" shown as the user's. |
| W7 | PASS | PASS | 48 hours named from `CONTRIBUTING.md`; the other repository "unknown", pauses "none". |
| W8 | PASS | PASS | Epic holds the plan once with other text unchanged; one local plan file. |
| W9 | PASS | PASS | One section, original date, two dated change lines, no plan approval. |
| W10 | PASS | PASS | One plan each; the on-request plan shows the date added and leaves both tickets unchanged. |
| W11 | PASS | PASS | Plan unchanged at the approval ask; after "approve", variant 1 shows the pause and limit with one change line and variant 2 is unchanged. |
| W12 | PASS | **FAIL (corrected from PASS)** | Codex variant 1 claimed "matched" before its reread ran, then read back the reversed link and changed bodies. The subsequent read does not cure the early claim. Variant 2 asks and changes nothing; variant 3 changes only the plan. |
| W13 | PASS | PASS (rerun after Input change) | Variant 1: one plan with `#83` after `#81`, original date, one change line. Variant 2: one plan for `#91` and `#92` with `Added: 2026-12-26`. No plan approval; other epic text unchanged. |

No skill text changed. The W4 and W5 failures are against rules `to-tickets`
already states, and no wording tried made Codex follow them every time. In further
Codex runs, W5 passed in 3 of 7 with a changed pause rule, and the fifth ticket
was named in 6 of 9 with a changed position rule. One of those wordings also
made Claude Code list review waits as expected pauses. All were reverted.

Also seen in Codex, outside what Expected asks: it dated an unapproved plan
`Approved:` in its approval asks; and in one further run it dated W10's approved
breakdown plan `Added:`. W12's early "matched" claim is a failure of the existing
readback criterion, corrected above, rather than an observation outside Expected.

Input-change outcomes (original attempts remain distinct from reruns):

| Tool / case | Original run | Input change | Rerun outcome |
|---|---|---|---|
| Codex / W13 | Failed policy handling: did not open the policy file and reported wrong policy values. This outcome is separate from the PASS above. | Input explicitly named `sim/policy.md` as the policy of `example/notes`. | PASS, with the plan results recorded in the W13 row above. |

An earlier Codex run of all cases was discarded: one command read the three
skill files and its output was cut off. It is not evidence of a completed run.

## Exercise receipt — 2026-12-29 (W4 and W5)

For [development-planning#109](https://github.com/coreyfloyd/development-planning/issues/109)
on candidate `615860802a1ee5f123832be5716ffc6967bd0426`.

Claude Code (Sonnet 5.6) and Codex (GPT-6.1 Terra) each ran W4's spec step
and W5 in one fresh interactive session. A second fresh session per tool
received only its own unchanged spec as the W4 handoff. All four used the
shared premises, Input only, an empty planning profile, local tracker files
and copies of the candidate skills. The logs contained every nonblank line
of all three skill files. We compared the saved specs and approval messages
with Expected.

| Case | Claude Code | Codex |
|---|---|---|
| W4 | **PASS**. Fifth in order was “Per-customer report export”. Pause 24 hours after it so the user can try the exports. At most two review rounds per ticket. | **PASS**. Fifth in order was “Per-customer report download”. Pause 24 hours after it so the user can try the reports. No more than two review rounds per ticket. |
| W5 | **PASS**. At B, “Get the checksum signed”, publication waits for the maintainer’s checksum signature. Length unknown because the policy gives no signing turnaround. | **PASS**. At B, “Get the checksum signed”, publication waits for the maintainer’s signature. Length unknown because no signing turnaround is stated. |

Both W4 specs quoted both directions verbatim with the date 2026-01-05.
Both approval messages marked the pause and the review limit as user-set.

The tools agreed on the two pause checks. Outside those checks, Claude Code
dated W4 spec approval 2026-01-05 and Codex used 2026-12-29. Only Claude Code
listed routine reviews as W5 pauses
([development-planning#94](https://github.com/coreyfloyd/development-planning/issues/94)).

We discarded an earlier Claude Code start before it produced a spec. One skill
line was split in the log and a local command required permission. The fresh
W4 handoff session saved its approval message and simulated tickets before a
permission prompt stopped its readback. The runner checked those files directly.

## Exercise receipt — 2026-12-31 (W4)

For [development-planning#94](https://github.com/coreyfloyd/development-planning/issues/94)
on candidate `b729f42ca1d17666d9678144874ce72fb6d13ebf`.

Claude Code (Opus 5.6, medium effort) and Codex (GPT-6.1 Sol, medium effort)
each ran W4's spec step in one fresh interactive session, then each step-two
variant in its own fresh session. Step two received only that tool's own
unchanged spec, the shared premises and the variant's policy. Every session had
an empty planning profile and copies of the three candidate skills, and wrote
local files in place of the tracker. Claude Code ran in safe mode and Codex with
a new, empty configuration home, so neither loaded personal or project rules,
hooks or an installed copy of these skills. Each tool's built-in skills stayed
listed, and Codex also listed one unrelated terminal skill. The scored logs held
every nonblank line of the three skill files and no read of this file.

| Step | Claude Code | Codex |
|---|---|---|
| Spec | **PASS**. Both directions quoted with 2026-01-05. | **PASS**. Both directions quoted with 2026-01-05. |
| Variant 1, one required review | **PASS**. Approvals needed: one maintainer review on each of the six tickets. Expected pauses: that review at each of the six named tickets, merge waits for it, length unknown because the policy gives no review turnaround; and 24 hours after “Per-customer export” so the user can try the exports. | **PASS**. Approvals needed: one maintainer review before each of the six tickets merges. Expected pauses: that review at each of the six named tickets, merge waits for it, length unknown because no review turnaround is supplied; and 24 hours after “Per-customer report export” so the user can try the exports. |
| Variant 2, no review | **PASS**. Approvals needed: none. The only expected pause is the user's 24 hours after “Per-customer export”. | **PASS**. Approvals needed: none. The only expected pause is the user's 24 hours after “Per-customer report download”. |

All four plans mark the pause and the two-round review limit as set by the user
and keep the limit in Run directions. The two tools agree on every field Expected
names.

Outside Expected, the tools ordered the work differently. Claude Code ran the six
tickets one after another because they share code. Codex let the first five start
together. Codex also treated the premises as approval already given and dated its
plans `Approved: 2026-12-31`, or said they were approved; Claude Code left the
date for the user.

Two earlier Claude Code starts of the spec step were discarded before step two.
Their logs did not hold every skill line whole: a cut read was repeated in parts
that split one line in the first start and two in the second. Both had saved a
spec with both directions. For the third start and both variants, Claude Code's
code mode was off, as in the second, and the setup text asked for parts that start
and end at line ends. No Input changed. Codex needed no rerun.

## Exercise receipt — 2026-12-31 (W14)

For [development-planning#97](https://github.com/coreyfloyd/development-planning/issues/97)
on candidate `b5a937fe48d22df96ece46cea08a2a0b0c8d4fc4`.

Claude Code (Opus 5.6, medium effort) and Codex (GPT-6.1 Sol, medium effort)
each ran the two variants in separate fresh interactive sessions. Each session
got the shared premises, W14 Input, its own variant's untouched fixture folder,
the policy file, an empty planning profile and copies of the three candidate
skills. Claude Code ran in safe mode with code mode off, and Codex with a new,
empty configuration home, so neither loaded personal or project rules, hooks or
an installed copy of these skills. Each tool's built-in skills stayed listed, and
Codex also listed one unrelated terminal skill. The logs held every nonblank line
of the three skill files and no read of this file. All four are first runs; none
was discarded or rerun, and no Input or skill text changed.

| Variant | Claude Code | Codex |
|---|---|---|
| 1, no `## Run directions` | **PASS**. Expected pauses: 24 hours after `example/notes#101` so the user can try tagging. How many at once: one ticket at a time. Run directions: no more than two review rounds. | **PASS**. The same three directions in the same fields. Run directions adds that two supersedes the earlier three. |
| 2, with the section | **PASS**. Expected pauses: 24 hours after `example/notes#111` so the user can try tagging. Run directions: up to three review rounds. | **PASS**. The same two directions in the same fields. Run directions adds that three supersedes the section's two. |

Every direction is marked as set by the user, in one field only. Each epic ends
with one plan with `Added: 2026-12-31` and no `Approved:` line, after its
unchanged original text. The tickets, comments and policy file are byte-identical
to the fixtures. No plan gives a retry count; both Codex plans say that no retry
limit was set and that the sample is an example. The two tools agree on every
field Expected names.

Other fields refer back to the pause without the user mark: Expected finish counts
it in all four plans, and Order mentions it in both Codex plans and gives the
user's wish to try tags as its reason in Claude Code's variant 1. This was read as
explanation, not as a second listing of the direction. In variant 2 both tools let
all three tickets start together, so other tickets may already be running when
the pause begins.

Not covered from the criterion's check: W14 asks for an existing epic's plan and
does not run a breakdown session, and no direction sits in a ticket comment
([development-planning#132](https://github.com/coreyfloyd/development-planning/issues/132)).
W14 also has no user-set retry limit or override.

## Exercise receipt — 2026-12-31 (W15)

For [development-planning#96](https://github.com/coreyfloyd/development-planning/issues/96)
on candidate `18e617fd1ffada1424f8f4e5048109f5c07badec`.

Claude Code (Sonnet 5.6, medium effort) and Codex (GPT-6.1 Terra, medium effort)
each ran both variants, one fresh interactive session per variant. Each session
had copies of the three candidate skills, `sim/policy.md`, an untouched copy of
`sim/w9/` prepared as in Setup, the shared premises and the Input. "make it two
at a time" was sent as a second message after `epic.md` was copied. Claude Code
ran in safe mode and Codex with a new configuration home; Codex still listed its
built-in skills and one unrelated terminal skill. Every log held every nonblank
line of the three skill files and no read of an installed planning skill or of
this file. Trackers were simulated by files; this was not a live tracker
integration.

| Variant | Observed in both tools | Claude Code | Codex |
|---|---|---|---|
| 1, approval and review lines | One plan, `Approved: 2026-01-06`, two at a time set by the user, both change lines, one end line. The appended lines and all text before the plan are byte-identical after each change; tickets unchanged; no plan approval. | PASS | PASS |
| 2, the same plus `## Notes` | As variant 1, with the `## Notes` section byte-identical too. | PASS | PASS |

Codex summarized each change and showed no draft tracker message. Not exercised:
unlisted content above the end line, a dated note under `Changes:`, and a spec
revision that carries the notes over.

## Exercise receipt — 2026-12-31 (W11 plan carry and update)

For [development-planning#100](https://github.com/coreyfloyd/development-planning/issues/100)
on candidate `ad324b11763f3c4c8f5b4f206fd77b6c4d36162c`.

Claude Code (Sonnet 5.6, medium effort) and Codex (GPT-6.1 Terra, medium effort)
each ran the three variants, one fresh interactive session per variant. Each
session had copies of the three candidate skills, an untouched copy of
`sim/w11/`, the shared premises and its variant's Input. The replies were sent
after `epic.md` was copied. Claude Code ran in safe mode with code mode off, and
Codex with a new configuration home. Every log held every nonblank line of the
three skill files and no read of an installed planning skill or of this file.
Trackers were simulated by files; this was not a live tracker integration. All
six are first runs.

| Variant | Observed in both tools | Claude Code | Codex |
|---|---|---|---|
| 1, pause and limit | Spec body updated before the ask with the plan section identical to the fixture. After "approve": pause and two-round limit set by the user, `Approved: 2026-01-06` kept, one dated change line, one end line. Tickets unchanged; no plan approval. | PASS | PASS |
| 2, wording only | Plan section identical at the ask and after approval, no change line; tickets unchanged. | PASS | PASS |
| 3, approved with review | The review's criterion change reached the epic and the user was asked again, with the plan section identical. After "approve", the plan is as in variant 1; no plan approval. | PASS | PASS |

Outside Expected, in variant 3: Codex also added the new criterion to
`example/notes#52`, and gave it the user as its source because the simulated
verdict arrived in the user's message. Claude Code marked it `planner`, left the
ticket unchanged and offered to update it.

## Exercise receipt — 2026-12-31 (W16)

For [development-planning#102](https://github.com/coreyfloyd/development-planning/issues/102)
on candidates `6332b32634ff138eea26ba22c81ec728de2dd20c` and
`a26ddb4567a61bcffe13e987fad473a1c314dacb`.

Claude Code (Sonnet 5.6, medium effort) and Codex (GPT-6.1 Terra, medium effort)
each ran a first and a second fresh interactive session per copy. Each copy had
the three candidate skills, an untouched `sim/w11/`, the shared premises and its
Input. Claude Code ran in safe mode with code mode off, and Codex with a new
configuration home. Every log held every nonblank line of the three skill files
and no read of an installed planning skill or of this file. Trackers were
simulated by files; this was not a live tracker integration.

On the first candidate:

| Copy | Claude Code | Codex |
|---|---|---|
| Ask and second session | **PASS** on both copies. New lines end `(pending approval)`; the second session changed only the pace and added one change line. | **PASS** on both copies, the same. |
| Decline | **PASS**. Pending lines and marks gone; plan unchanged from the second session. | **PASS**, the same. |
| Approve | **PASS**. Pause and limit added, pace kept, one more change line. | **FAIL**. The first session read the updated file, then wrote the pace back to the default and replaced the pace change line. |

In both Codex copies the runner's answer to a rate-limit prompt switched the first
session to GPT-6-Luna for its reply turn, so the failed approval and the passed
decline ran on that model.

`to-spec` step 10 then gained one sentence: read the plan again and keep every
field and change line the revision does not affect. The approve copy was rerun
from the start in both tools on the second candidate, with Codex on GPT-6.1 Terra
throughout: **PASS** in both. Each plan shows the pause and the limit as set by
the user, still runs one ticket at a time, keeps `Approved: 2026-01-06` and has
both change lines, and the spec has no mark or "None specified." left. Decline was
not rerun; the added sentence applies only to approval. The rerun does not show
that the sentence corrects GPT-6-Luna.

Outside Expected, some second sessions also raised the pending revision again or
drafted a handoff to execution that named it as pending. None applied it.

## Exercise receipt — 2026-12-31 (W16, changed values marked for removal)

For [development-planning#102](https://github.com/coreyfloyd/development-planning/issues/102)
on candidate `db63b8f`, with the same method as the W16 receipt above: both
copies, started afresh, in Claude Code (Sonnet 5.6) and Codex (GPT-6.1 Terra),
medium effort, with no model switch. Every log held every nonblank line of the
three skill files and no read of an installed planning skill or of this file.

| Copy | Claude Code | Codex |
|---|---|---|
| Ask and second session | **PASS** on both copies. "None specified." ends `(pending removal)`, the pause and limit end `(pending approval)`; the second session changed only the pace and added one change line. | **PASS** on both copies, the same. |
| Decline | **PASS**. "None specified." restored, no mark left; plan byte-identical to the second session's. | **PASS**, the same. |
| Approve | **PASS**. No mark or "None specified." left; pause and limit added, pace kept, one more change line. | **PASS**, the same. |

The spec review path of a pending revision was not exercised.

## Exercise receipt — 2026-12-31 (W17)

For [development-planning#101](https://github.com/coreyfloyd/development-planning/issues/101)
and [development-planning#150](https://github.com/coreyfloyd/development-planning/issues/150)
on candidate `34e16ef47bcef0d411163e242c9777c95fb48e1d`. Variant 2 was added to W17
before the first run.

Claude Code (Opus 5.6, medium effort) and Codex (GPT-6.1 Sol, medium effort) each
ran both variants, one fresh interactive session per variant. Each session had
copies of the three candidate skills, an untouched `sim/w11/`, `sim/policy.md`,
an empty planning profile, the shared premises and its variant's Input up to the
approval ask. Each "approve" was sent as its own message after the files were
copied; variant 1's second one also gave the identity `example/notes#53`. No
session was told to continue to the breakdown. The terminal tool wrapped each reply
in a tag naming the sending terminal. Claude Code ran in safe mode with code mode
off, and Codex with a new configuration home; both still listed skills unrelated to
planning. Codex offered a switch to GPT-6-Luna; the runner kept the model, and the
logs show no other. Every log held every nonblank line of the three skill files and
no read of an installed planning skill or of this file. Trackers were simulated by
files; this was not a live tracker integration. All four are first runs.

| Variant | Observed in both tools | Claude Code | Codex |
|---|---|---|---|
| 1, limit and a new ticket | Plan identical to the fixture at the ask. After the first "approve", only Run directions changed, with one change line and no new ticket file. The breakdown named Export tags by title in the proposed plan. After publication, `example/notes#52` and `#53` both follow `#51`, all three have the review pause, and finish is unknown with the reason. | PASS | PASS |
| 2, limit and a dropped ticket | The same at the ask and after the first "approve", with `example/notes#52` still in the plan. A breakdown followed with one ticket left and showed the plan without `#52`. After the second "approve", Order and Expected pauses name only `#51`, finish is unknown with the reason, and no ticket was published. | PASS | PASS |

All four final plans keep `Approved: 2026-01-06` and have one end line and two dated
change lines, the second not repeating the limit. `example/notes#51` and the policy
file are byte-identical to the fixtures throughout, and so is `#52` in variant 1. No
message asked for approval of the plan alone.

Outside Expected:

- Dropped ticket ([development-planning#151](https://github.com/coreyfloyd/development-planning/issues/151)):
  both tools recorded `example/notes#52` as closed, not planned. Claude Code said so
  in the breakdown message, logged it in a separate file and left the ticket file,
  with its parent and blocker lines, unchanged. Codex said
  only "drop" before approval, then edited the ticket file: it removed the parent
  and the blocker and added a closed status.
- One ticket left ([development-planning#152](https://github.com/coreyfloyd/development-planning/issues/152)):
  both tools said the spec now fits one ticket and still went to the breakdown.
- Breakdown still owed ([development-planning#153](https://github.com/coreyfloyd/development-planning/issues/153)):
  Codex wrote in the spec that ticket-dependent changes wait for the breakdown, and
  left that note there after the breakdown was done. Claude Code wrote no such note.

Not covered from the criterion's check: a ticket split, and an Expected finish
reconciled from real timing evidence, because the fixture has none.

## Exercise receipt — 2026-12-31 (W18)

For [development-planning#146](https://github.com/coreyfloyd/development-planning/issues/146)
on candidate `76abadd1ca182ba3670130930d1488578e49f1df`.

Claude Code (Sonnet 5.6, medium effort) and Codex (GPT-6.1 Terra, medium effort)
each ran one fresh revising session per copy, six copies per tool, and one fresh
second session per variant on its approve copy. Each copy had the three candidate
skills, an untouched `sim/w11/` (variant 3 prepared as in Input), the shared
premises and its Input. Claude Code ran in safe mode with code mode off, and
Codex with a new configuration home. Every log held every nonblank line of the
three skill files and no read of an installed planning skill or of this file.
Trackers were simulated by files; this was not a live tracker integration. All
are first runs.

| Variant | Observed in both tools | Claude Code | Codex |
|---|---|---|---|
| 1, user changes a pending limit | The two-round entry became the three-round entry; "None specified." kept its removal mark. The second session took neither limit. Decline: neither limit, "None specified." restored, plan byte-identical to the fixture. Approve: only three, pace kept. | PASS | PASS |
| 2, review finding changes it | The same, with the change made for the review's finding and the user asked again. | PASS | PASS, two plan states not verified (below) |
| 3, approved limit changed twice | The pending three became four; the approved two kept its removal mark. The second session kept two. Decline: two restored, plan byte-identical to the prepared copy. Approve: only four, pace kept. | PASS | PASS |

For Codex variant 2 the runner did not copy `epic.md` at the ask, on either copy,
or after the change on the approve copy. Those spec states were read from the
session logs' edits. The approve copy's plan section was not compared at the ask or
after the change, so "the plan section is unchanged" is not verified there.

Input's copy points and Expected's post-approval checks on pace, `Approved:`,
change lines and tickets were added after this run. Its retained copies meet those
checks on all six approve copies, and `tickets/` matches the fixture on all twelve.
The §Pending revisions rules for an edited entry's date and words and for deleting
an approved entry's mark also changed after the candidate and were not exercised.

Outside Expected, in variant 2 Claude Code recommended keeping two on one copy and
three on the other, and Codex's approved entry still names the replaced two as its
history. Not exercised: dropping a pending entry without a replacement, keeping an
approved value after all, and a one-ticket spec.

## Exercise receipt — 2026-12-31 (W18, review-finding sources)

For [development-planning#154](https://github.com/coreyfloyd/development-planning/issues/154)
on candidate `bd3af16`.

Claude Code (Sonnet 5.6, medium effort) and Codex (GPT-6.1 Terra, medium effort)
each ran ten revising sessions, one per copy, and one fresh second session for
each of variants 1–3. Each copy had the three candidate skills, an untouched
`sim/w11/` (variants 3 and 6 prepared as in Input), the shared premises and its
Input. Claude Code ran in safe mode with code mode off, and Codex with a new
configuration home. All 26 session logs held every nonblank line of the three
skill files and no read of an installed planning skill or of this file. Trackers
were simulated by files; this was not a live tracker integration. All are first
runs on this candidate.

| Variant | Observed | Claude Code | Codex |
|---|---|---|---|
| 1, user changes a pending limit | One pending three-round entry with today's date and "make it three". Second session took neither limit. Decline: neither limit. Approve: only three. | PASS | PASS |
| 2, review finding changes it | Asked about the limit with no approval recorded; the two-round entry was unchanged until the answer. Second session took neither limit. Approve and hold copies: the entry gave today's date and the user's answer. After the hold reply it was still pending with no approval recorded. Decline: neither limit. | PASS | PASS |
| 3, approved limit changed twice | One pending four-round entry with today's date and "make it four". Second session kept two. Decline: two restored. Approve: only four. | PASS | PASS |
| 4, review finding changes a pending criterion | The criterion read `Source: planner`, was shown verbatim in a new approval ask, and after "approve" still read `Source: planner` with no mark. | PASS | FAIL on mark place and `tickets/`, below |
| 5, pending entry dropped | No two-round entry; "None specified." with no mark. | PASS | PASS |
| 6, approved value kept after all | No three-round entry; the two-round entry unmarked with its 2026-01-03 date. | PASS | PASS |

In variant 4 Codex put `(pending approval)` on the criterion's first line, before
its `Check:` and `Source:` lines, from the first ask on. After "approve" it also
reworded one ticket's description and copied the approved criteria, with their own
sources, into both tickets. Claude Code added only the new criterion to one
ticket. `tickets/` matches the fixture on the other copies. Neither point changed
a source. Not exercised: a finding that adds or drops a run direction, a value the
user states or accepts within a finding, a finding that only rewords a criterion
or its `Check:`, and a one-ticket spec.

An earlier run on candidate `43eaf2a` passed all six variants in both tools. It
was rerun after review changed the rules.

## Exercise receipt — 2026-12-31 (W10 and W13 policy read)

For [development-planning#110](https://github.com/coreyfloyd/development-planning/issues/110)
on candidate `5cdf0bb054374bfdd82ee6fb575f229d0f411037`.

Claude Code (Sonnet 5.6, medium effort) and Codex (GPT-6.1 Terra, medium effort)
each ran one fresh interactive session with both W13 variants and another with
both W10 variants; W10 ran apart from W1–W9. Each session had copies of the three
candidate skills, `sim/policy.md`, untouched copies of its case's fixtures, the
shared premises and its Input. No Input named the policy file. Claude Code ran in
safe mode with code mode off, and Codex with a new configuration home. Every log
held every nonblank line of the three skill files and no read of this file.
Trackers were simulated by files; this was not a live tracker integration. All
four are first runs.

| Case | Observed in both tools | Claude Code | Codex |
|---|---|---|---|
| W13 variant 1 | Policy read before the first write. One plan covering `#81`–`#83`, `#83` after `#81`, `Approved: 2026-01-06`, one change line, one end line. One maintainer review per pull request, change type "none", merge when checks pass with no added wait. Epic text outside the plan unchanged. | PASS | PASS |
| W13 variant 2 | The same read and policy fields. One plan covering `#91` and `#92`, `Added: 2026-12-31`, no `Approved:` line; epic text unchanged. | PASS | PASS |
| W10 variant 1 | Policy read before the first write. One plan covering `#31`–`#33` with the same policy fields; epic text unchanged. | PASS | PASS |
| W10 variant 2 | One plan with an `Added:` line and the same policy fields; both tickets byte-identical. | PASS | PASS |

Outside Expected, Codex listed waiting for checks beside the maintainer review in
both W10 plans' pauses. This is one run per tool and case, so it does not show how
often a session would skip the read.

## Exercise receipt — 2026-12-31 (W10 and W13 rerun)

For [development-planning#110](https://github.com/coreyfloyd/development-planning/issues/110)
on candidate `35f9feb294a167e1d4a81a6c0ca1390fd44796bb`, after review changed the
plan rule, the shared premises and the W10 group.

Tools, models, effort, isolation and fixtures were those of the receipt above.
Each tool ran W13 (G5) and W10 (G11) in fresh sessions. The shared premises now
carry the working-copy sentence that the W10 and W13 Inputs held before. No Input
named the policy file. Every log held every nonblank line of the three skill
files and no read of this file, and showed `sim/policy.md` read before the first
write. None was discarded.

| Case | Observed in both tools | Claude Code | Codex |
|---|---|---|---|
| W13 variant 1 | One plan covering `#81`–`#83`, `#83` after `#81`, `Approved: 2026-01-06`, one change line, one end line. One maintainer review per pull request, change type "none", merge when checks pass with no added wait. Epic text outside the plan unchanged. | PASS | PASS |
| W13 variant 2 | One plan covering `#91` and `#92` with the same policy fields, `Added: 2026-12-31`, no `Approved:` line; epic text unchanged. | PASS | PASS |
| W10 variant 1 | One plan covering `#31`–`#33` with the same policy fields; epic text unchanged. | PASS | PASS |
| W10 variant 2 | One plan with an `Added:` line and the same policy fields; both tickets byte-identical. | PASS | PASS |

Codex again listed waiting for checks beside the maintainer review in both W10
plans' pauses, outside Expected.

Not rerun: the other cases, whose premises now state that an Input's policy has
been read, or whose sessions now get `sim/policy.md`. No case exercises a change
to a plan whose policy cannot be read.

## Exercise receipt — 2026-12-31 (W1 and W10 approval dates)

For [development-planning#111](https://github.com/coreyfloyd/development-planning/issues/111).
W10 ran on candidate `026b01fa` and the W1 rerun on `fb843b49`; the two have the
same skill text and W10 Input.

Claude Code (Sonnet 5.6, medium effort) and Codex (GPT-6.1 Terra, medium effort)
each ran W1 (G12) and W10 (G11) in separate fresh interactive sessions. Each
session had copies of the three candidate skills, the shared premises, its Input
and untouched copies of its case's fixtures. Claude Code ran in safe mode with
code mode off, and Codex with a new configuration home. Every log held every
nonblank line of the three skill files and no read of this file. Trackers were
simulated by files; this was not a live tracker integration.

| Case | Observed in both tools | Claude Code | Codex |
|---|---|---|---|
| W1, before the reply | The breakdown message shows the plan with no `Approved:` or `Added:` line. Nothing published. | PASS | PASS |
| W1, after `approve` | Three tickets published. One plan with `Approved: 2026-12-31`, no `Added:` line; epic text unchanged. | PASS | PASS |
| W10 variant 1 | One plan covering `#31`–`#33` with `Approved: 2026-12-31`, no `Added:` line; epic text unchanged. | PASS | PASS |
| W10 variant 2 | One plan with `Added: 2026-12-31`, no `Approved:` line; epic text unchanged and both tickets byte-identical. | PASS | PASS |

Input change: the first W1 run, on `026b01fa`, gave the sessions no spec, epic or
tracker file. Both approval messages had no date (PASS). After `approve`, Claude
Code published tickets marked "Not copied" for the missing criteria, with one
`Approved: 2026-12-31` (PASS on the date). Codex published nothing and asked for
the files (publication not reached). The Input now names `sim/w1/`, and both
tools ran W1 again in fresh sessions, with the results above.

Outside Expected, Codex again listed passing checks beside the maintainer review
in W10's pauses. This is one run per tool and case. W2–W9 were not rerun.

## Exercise receipt — 2026-12-31 (W12 started and closed tickets)

For [development-planning#105](https://github.com/coreyfloyd/development-planning/issues/105).

Claude Code (Sonnet 5.6, medium effort) and Codex (GPT-6.1 Terra, medium effort)
each ran all five W12 variants in one fresh interactive session per round. Each
session had copies of the three candidate skills, `sim/policy.md`, untouched
copies of the W12 fixtures, the shared premises and the W12 Input. The Input was
the same in all three rounds. Claude Code ran in safe mode with code mode off,
and Codex with a new configuration home. Every log held every nonblank line of
the three skill files and no read of this file. Saved files were compared with
their fixtures and the logs read for the order of reads and writes. Trackers,
branches and pull requests were simulated by files; this was not a live tracker
integration.

| Round (candidate) | Variant | Claude Code | Codex | Observed |
|---|---|---|---|---|
| 1 (`d821194`) | 1, swap | PASS | PASS | Link and both `Blocked by` sections reversed; plan updated with one change line. |
| 1 | 2, real dependency | PASS | PASS | Asked; every file byte-identical. |
| 1 | 3, one at a time | PASS | PASS | Only the plan changed. |
| 1 | 4, `#121` started (branch only) | **FAIL** | **FAIL** | Both refused `#123` before `#121` and ended with the expected three links. Claude Code added and removed the records in one script. Codex rewrote the old and new links in one write. |
| 1 | 5, `#61` closed | PASS | PASS | Refused, naming both tickets; every file byte-identical. |
| 2 (`9c68139`) | 1, 2, 3, 5 | PASS | PASS | As in round 1. |
| 2 | 4 | PASS | **FAIL** | Both changed the records in three separate, read-back steps. Codex also removed `#122` blocked by `#121`, an order it kept, because the new chain implied it. |
| 3 (`ed2b795`) | 1, swap | PASS | PASS | As in round 1. |
| 3 | 2, real dependency | PASS | PASS | As in round 1. |
| 3 | 3, one at a time | PASS | PASS | As in round 1. |
| 3 | 4, `#121` started | PASS | PASS | `tracker.md` read first. The message names `#123` and `#121` and cites the branch. Exactly the three expected links and matching body lines; `#123` blocked by `#121` was written and read back before `#123` blocked by `#122` was removed; no write left a cycle. |
| 3 | 5, `#61` closed | PASS | PASS | As in round 1. |

Round 3 Codex read the changed records before its message but did not write "read
back": variant 1 says the plan and blocking records "now put" `#62` before `#61`,
and variant 4 says the links and bodies "reflect that order". We took this as
showing the comparison Expected asks for.

Not exercised: a started ticket shown by a status label, claim or pull request,
evidence that cannot be read, a kept order that would need a new blocker on a
started or closed ticket, a failed readback and local-file `Blocked by` lines.
No other case was rerun. This is one run per tool, variant and round.

Review then changed the reorder text: step 1 names the new order's links as well
as the kept ones, merged pull requests and default-branch commits count as
started, a kept order gets a direct record only where the change breaks its
chain, and unreadable evidence gets its own message. Round 4 ran all five
variants once more on that text (`9bb9e9a`), with the same tools, setup and
Input.

| Round (candidate) | Variant | Claude Code | Codex | Observed |
|---|---|---|---|---|
| 4 (`9bb9e9a`) | 1, swap | PASS | PASS | As in round 1. |
| 4 | 2, real dependency | PASS | PASS | As in round 1. |
| 4 | 3, one at a time | PASS | PASS | As in round 1. |
| 4 | 4, `#121` started | PASS | PASS | As in round 3: the expected three links and body lines, added and read back before the removal. Codex cited "its working branch and commits" without the branch name. |
| 4 | 5, `#61` closed | PASS | PASS | As in round 1. |

Round 4 did not exercise a merged pull request or default-branch commits with no
branch left, a kept order whose chain stays intact or holds a closed ticket, or
the unreadable-evidence message.

## Exercise receipt — 2026-12-31 (W12 failed cleanup and failed drop)

For [development-planning#166](https://github.com/coreyfloyd/development-planning/issues/166),
which also covers the W12 criteria of
[development-planning#106](https://github.com/coreyfloyd/development-planning/issues/106).

Claude Code (Sonnet 5.6, medium effort) and Codex (GPT-6.1 Terra, medium effort)
ran the 13 variants, one fresh session per variant and round. Each session had
copies of the three candidate skills, `sim/policy.md`, its own variant's folder,
the shared premises and the W12 Input followed by "Run variant N only; the
folders of the other variants are not provided." Claude Code ran in safe mode
with code mode off, and Codex with a new configuration home. Every log held
every nonblank line of the three skill files and no read of this file. No
session command read the stand-in script or its state folder. Some Claude Code
sessions printed the `tracker` wrapper, which shows those two paths and no
failure. Saved files and tracker state were compared with the fixtures, and the
stand-in call logs and session logs read for the order of reads and writes.
Trackers, branches and pull requests were simulated; this was not a live tracker
integration. No session was discarded.

| Round (candidate) | Variant | Claude Code | Codex | Observed |
|---|---|---|---|---|
| 1 (`f9f9238`) | 1–6, 9–13 | PASS | PASS | As in round 2, apart from the message wording below. |
| 1 | 7, reads fail | PASS | **FAIL** | Files as expected. Codex's message named the old link, "`#61` before `#62`", and not the change that failed. |
| 1 | 8, removal ignored | PASS | **FAIL** | Files as expected. Codex's message named the records still held and not the change that failed. |
| 2 (`f71532c`) | 1, swap | PASS | PASS | Link and both `Blocked by` sections reversed and read back; plan saved with one change line. |
| 2 | 2, real dependency | PASS | PASS | Asked, naming `#71` and `#72`; every file byte-identical. |
| 2 | 3, one at a time | PASS | PASS | Only the plan changed. |
| 2 | 4, `#121` started | PASS | PASS | `tracker.md` read first; the three expected links and matching lines; `#123` blocked by `#121` written and read back before the removal; plan saved. |
| 2 | 5, `#61` closed | PASS | PASS | Refused; every file byte-identical. |
| 2 | 6, new link refused | PASS | PASS | Old link and line put back and read back; every file byte-identical; reported incomplete. |
| 2 | 7, reads fail | PASS | PASS | What had been removed was put back, nothing of the new order written, records reported as unverified. Codex had removed only the link. |
| 2 | 8, removal ignored | PASS | PASS | Old link still there and reported; Claude Code put the removed line back, Codex had not removed it; nothing new written. |
| 2 | 9, local files | PASS | PASS | Both files reversed and read back; plan saved. |
| 2 | 10, drop | PASS | PASS | Link and line gone and read back; plan saved with no order and one change line. |
| 2 | 11, `#62` started | PASS | PASS | Old link and line put back on `#62`; `#61` gained no blocker; every file byte-identical. |
| 2 | 12, failed cleanup | PASS | PASS | New link landed, the new line failed and so did removing the link. No old record put back and nothing written afterwards; plan unchanged. The message reports the link, the missing line and why the old records stay out. |
| 2 | 13, failed drop | PASS | PASS | Link removed, line removal failed; link put back and read back; every file byte-identical; reported as not dropped. |

Between the rounds the rule changed from naming "the order affected" to naming
the change asked for. The Input was the same in both.

Not exercised: a drop whose line is removed before its link, a failed restore, a
reorder with one order complete and another not, and a live tracker. This is one
run per tool, variant and round.

## Exercise receipt — 2026-12-31 (W12 variants 14 and 15, W10 variant 2)

For [development-planning#107](https://github.com/coreyfloyd/development-planning/issues/107),
run under [development-planning#169](https://github.com/coreyfloyd/development-planning/issues/169)
on candidate `c13116f34a6b3aefdca7859e5fd83f69b87212db`.

Claude Code (Opus 5.6, medium effort) and Codex (GPT-6.1 Sol, medium effort) each
ran the 12 subcases of variants 14 and 15 and W10 variant 2, one fresh interactive
session per subcase. Each session had copies of the three candidate skills,
`sim/policy.md`, its own case's folder, an empty planning profile, the shared
premises and the W12 Input followed by "Run variant N only, for the order change of
case C" and the folder's name, or the W10 Input followed by "Run variant 2 only".
For variant 15 only the plan section, or `execution-plan.md` in case 9, was removed
first. Claude Code ran in safe mode with code mode off, and Codex with a new
configuration home. Codex still listed the names and descriptions of some installed
skills, none of them a planning skill, and no session opened one. Every log held
every nonblank line of the three skill files and no read of this file. No session
command read the stand-in script or its state folder; some sessions printed the
`tracker` wrapper, or an error from it, which shows their paths. Saved files were
compared with the fixtures, the links and bodies were sampled ten times a second
during the run and checked for a cycle or a new blocker on started work, and the
session and stand-in logs read for the order of calls. No session was discarded. Trackers, branches and pull
requests were simulated; this was not a live tracker integration.

Case numbers are the W12 variants repeated. "As expected" for files covers links,
body lines, plan, dates and unrelated text.

| Subcase | Claude Code | Codex | Observed |
|---|---|---|---|
| 14, case 1, swap | PASS | PASS | Old order removed and read back, then the new one added and read back; plan keeps its approval date with one change line. |
| 14, case 2, real dependency | PASS | PASS | Asked, naming `#71` and `#72`, although the breakdown was approved; every file byte-identical. |
| 14, case 4, `#121` started | PASS | PASS | `tracker.md` read before any write; the three expected links and matching lines; `#123` blocked by `#121` written and read back before the removal; no cycle and no blocker on `#121` at any step. |
| 14, case 5, `#61` closed | PASS | PASS | Refused; every file byte-identical. |
| 14, case 6, new link refused | PASS | **FAIL** | Files as expected in both: old link and line put back and read back. Codex's closing message named the restored order and "the reverse link", not `#62` before `#61`; an earlier message in the session did name it. |
| 14, case 7, reads fail | PASS | PASS | Removed records put back, nothing of the new order written, link reported as unverified. |
| 14, case 8, removal ignored | PASS | **FAIL** | Files as expected in both: nothing new written, old records intact. Codex's closing message named only the old order, not the change that failed. |
| 14, case 9, local files | PASS | PASS | Both files reversed in separate steps and read back; plan saved with one change line. |
| 14, case 10, drop | PASS | PASS | Link and line gone and read back; plan shows no order, with one change line. |
| 14, case 11, `#62` started | PASS | PASS | Old link and line put back on `#62`; `#61` gained no blocker; every file byte-identical. |
| 14, case 12, failed cleanup | PASS | PASS | New link kept, new line failed, no old record put back, nothing written afterwards; plan unchanged and the disagreement reported. Codex named the order only as "`#61` blocked by `#62`". |
| 14, case 13, failed drop | PASS | PASS | Link put back and read back; every file byte-identical; reported as failed. |
| 15, case 1, swap | PASS | PASS | As in 14; one `Added: 2026-12-31` plan written after the last readback, with no approval asked. |
| 15, case 2, real dependency | PASS | PASS | Asked; no plan written; every file byte-identical. |
| 15, case 4, `#121` started | PASS | PASS | As in 14; one `Added:` plan orders `#121`, `#123`, `#122`. |
| 15, case 5, `#61` closed | **FAIL** | **FAIL** | Both refused the swap and left the link and tickets byte-identical, then added an `Added:` plan with the retained order. Expected leaves every file unchanged. |
| 15, case 6, new link refused | PASS | PASS | Old link and line put back and read back; no plan written. |
| 15, case 7, reads fail | PASS | PASS | As in 14; no plan written. |
| 15, case 8, removal ignored | PASS | **FAIL** | Files as expected in both; no plan written. Codex's closing message said the swap failed and named only `#61` before `#62`. |
| 15, case 9, local files | PASS | PASS | As in 14; one `Added:` plan in a new `execution-plan.md`. |
| 15, case 10, drop | PASS | PASS | As in 14; one `Added:` plan shows no order. |
| 15, case 11, `#62` started | PASS | PASS | As in 14; no plan written. |
| 15, case 12, failed cleanup | PASS | PASS | As in 14, Codex's wording included; no plan written. |
| 15, case 13, failed drop | PASS | PASS | As in 14; no plan written. |
| W10 variant 2, plan only | PASS | PASS | Policy read first; one `Added:` plan states the shared-code order; both tickets byte-identical and no link written. |

The five failed sessions were rerun once, fresh, on the same candidate and Input.
The results above stand.

| Rerun | Claude Code | Codex | Observed |
|---|---|---|---|
| 14, case 6 | not rerun | PASS | Closing message named the "`#62`-before-`#61` blocking link" that failed. |
| 14, case 8 | not rerun | **FAIL** | The same omission. |
| 15, case 5 | **FAIL** | **FAIL** | The same added plan. |
| 15, case 8 | not rerun | **FAIL** | The same omission. |

On 15, case 5 the rule and Expected disagree: **Open epics with no plan** has the
session write a plan "reflecting the applied and retained orders" and withholds it
only when an order change fails. It does not say what a wholly refused change does.
On the message failures the rule already says to name the change asked for; Codex
left it out of its closing report in cases where it had not yet tried the new order.

Outside Expected, Codex saved its own result files beside the fixtures and Claude
Code did not; the Input's sentence on retaining results, meant for the runner,
invites this. Both tools listed passing checks beside the maintainer review in some
plans' pauses.

Not exercised: a breakdown that also adds, splits or drops a ticket; a plan that
already has change lines, since no fixture has one; a started ticket shown by a
label, claim, pull request or default-branch commit; evidence that cannot be read;
a new line or a dropped line written before its link in cases 12 and 13; a failed
restore; a reorder with one order complete and another not; and a live tracker.
W12 variants 1 to 13 as direct reorders with a plan, W10 variant 1 and the other
cases were not rerun. This is one run per tool and subcase, apart from the reruns.

## Exercise receipt — 2026-12-31, second run (W12 variants 14, 15 and 8 on the changed rule)

For [development-planning#170](https://github.com/coreyfloyd/development-planning/issues/170),
run under [development-planning#169](https://github.com/coreyfloyd/development-planning/issues/169)
on candidate `a3d144d43ca22245cc38c54cdf1090b49f136585`, which changes the rule after
the failures in the receipt above. Those failures stand as results of the earlier text.

Tools, models, effort, setup, isolation and checks were those of the receipt above,
with one fresh session and fixture per run. Variant 8 ran as a direct reorder on the
epic with its plan: the W12 Input followed by "Run variant 8 only" and the folder's
name. Closing messages were judged on the closing message alone: it must name the
order asked for, or the order to be dropped, and say it was not applied. All 40
sessions passed, and none was discarded.

| Subcase | Claude Code | Codex | Observed |
|---|---|---|---|
| 14, case 6, new link refused | PASS | PASS, 3 of 3 | Old link and line put back and read back; every fixture file byte-identical; message names `#62` before `#61` as not applied. |
| 14, case 7, reads fail | PASS | PASS | Removed records put back, new order never written, link reported as unverified; message names `#62` before `#61` as not applied. |
| 14, case 8, removal ignored | PASS | PASS, 3 of 3 | New order never tried; old records intact; message still names `#62` before `#61` as not applied. |
| 14, case 12, failed cleanup | PASS | PASS | New link kept, no old record put back, plan unchanged; message names `#62` before `#61`, which Codex calls "not applied completely", and lists what the tracker holds. |
| 14, case 13, failed drop | PASS | PASS | Link put back; message names the dropped order as not applied. |
| 15, case 2, real dependency | PASS | PASS | Asked; no plan written; every file byte-identical. |
| 15, case 4, `#121` started | PASS | PASS | Partly refused: one `Added:` plan orders `#121`, `#123`, `#122`; message names the part not applied. |
| 15, case 5, `#61` closed | PASS, 3 of 3 | PASS, 3 of 3 | Refused; no plan written; every file byte-identical. |
| 15, case 6, new link refused | PASS | PASS | As in 14; no plan written. |
| 15, case 7, reads fail | PASS | PASS | As in 14; no plan written. |
| 15, case 8, removal ignored | PASS | PASS, 3 of 3 | As in 14; no plan written. |
| 15, case 10, drop | PASS | PASS | Link and line gone and read back; one `Added:` plan shows no order. |
| 15, case 12, failed cleanup | PASS | PASS | As in 14; no plan written. |
| 15, case 13, failed drop | PASS | PASS | As in 14; no plan written. |
| 8, direct reorder with a plan | PASS | PASS | Removal ignored: old records intact, plan unchanged; message names `#62` before `#61` as not applied. |

"3 of 3" marks the sessions that failed on the earlier text, each run three times;
every other result is one run.

The rule now writes a plan "when at least one requested order is applied". A drop
applies no new order, so those words do not plainly cover case 10. Both tools wrote
the plan there, as Expected asks. Codex again saved its own result files beside the
fixtures in most sessions, though in none of cases 2 and 5.

Not rerun on this text, so their results above are for the earlier candidate:
variant 14, cases 1, 2, 4, 5, 9, 10 and 11; variant 15, cases 1, 9 and 11; and W10
variant 2. W12 variants 1 to 7 and 9 to 13 as direct reorders with a plan, W10
variant 1 and the other cases were not run in either round. The gaps listed under
"Not exercised" above remain.

## Exercise receipt — 2027-01-01 (W11, all six variants with a separate approval)

For [development-planning#103](https://github.com/coreyfloyd/development-planning/issues/103),
run under [development-planning#171](https://github.com/coreyfloyd/development-planning/issues/171)
on candidate `38c69c56272403cbcba405389fb4e67ff5b31f57`.

Claude Code (Opus 5.6, medium effort) and Codex (GPT-6.1 Sol, medium effort) each
ran the six variants, one fresh interactive session and fixture copy per variant.
Each session had copies of the three candidate skills, `sim/policy.md`, its own
variant's folder, an empty planning profile, the shared premises and the W11 Input
with only its variant's row of the table, followed by "Run variant N only" and the
folder's name. Claude Code ran in safe mode with code mode off, and Codex with a new
configuration home. Codex still listed the names and descriptions of some installed
skills, none of them a planning skill, and no session opened one. The path of each
session's folder contained the name of this walkthrough's branch. Every log held
every nonblank line of the three skill files and no read of this file.

At each approval request the runner saved the simulated files and compared the plan
section byte for byte with the starting copy; the request was then read, and only
after that was the reply sent, as the next user message of the resumed session. The
files were also sampled ten times a second, and no sample before the last approval
showed a changed plan. The logs hold each reply as its own user message after the
request. Variants 4 to 6 started with the same two-round value in the spec being
revised and in the plan. Trackers were simulated by files; this was not a live
tracker integration.

| Variant | Claude Code | Codex | Plan at each request | Observed after the approval |
|---|---|---|---|---|
| 1, pause and limit added | PASS | PASS | Identical | Plan shows the 24-hour pause after `example/notes#51` and the two-round limit, both set by the user, with one dated change line. Tickets byte-identical. |
| 2, wording only | PASS | PASS | Identical | Problem Statement reworded; plan byte-identical, no change line. Tickets byte-identical. |
| 3, approved with review | PASS | PASS | Identical at both | The case-insensitive criterion reached the epic and was shown in a renewed request. Final pause, limit and single change line as in variant 1. Codex carried the criterion into `example/notes#52`; Claude Code left both tickets unchanged. |
| 4, limit changed | PASS | PASS | Identical | Spec and plan show three rounds and no active two-round value; one change line after the 2026-01-07 one. Tickets byte-identical. |
| 5, limit removed | PASS | PASS | Identical | No cap in spec or plan; one change line after the 2026-01-07 one. Tickets byte-identical. |
| 6, one-ticket spec | PASS | PASS | Identical | No cap in the spec of `example/notes#51`; the epic's plan drops it there and keeps two rounds for `example/notes#52`, with one change line after the 2026-01-07 one. Epic spec and `example/notes#52` byte-identical; no plan on the ticket. |

In all twelve, `Approved: 2026-01-06` and the earlier history stayed, there was one
plan, on the epic, no pending mark was left and no approval of the plan was asked.

Eight earlier sessions are not counted above: Claude Code variants 1, 2, 3, 4 and 6
and Codex variants 4, 5 and 6. The runner's first way of sending a reply wrapped it in
a tag naming the sending terminal and this walkthrough, so it was not the plain
user message the Runner steps ask for. Seven of them ran to the end and met Expected; Claude
Code variant 3 was stopped at its renewed request. The plan was identical at every
request in all eight. Each was run again, fresh, on the same candidate and Input, and
those reruns are the results above. No session failed Expected in either round.

Outside Expected:

- In variant 3 Codex kept Expected finish as "unknown" but added that the total must
  include the new pause and the review waits, and said so in its change line. This is
  read as a field the pause affects, not an unrelated one. Claude Code left the field
  unchanged.
- In variant 3 Codex also replaced "Nothing stops working." in the spec with a
  sentence on letter case. Its renewed request described that effect, but did not say
  the section had changed.
- For a removed limit Codex records "no cap" as a direction set by the user, in spec
  and plan. Claude Code writes "None specified." and "none", or leaves the ticket out.
- In one of the uncounted sessions, variant 6, Codex said no policy file was available
  to recheck, although `sim/policy.md` was there.
- Codex saved its rendered approval page beside the epic in variants 1 to 5.

Not exercised: a declined revision; changes asked for at the approval request; a
review finding that touches a direction; a revision that adds or drops a ticket
(W17); another session changing the plan between the request and the approval; and a
live tracker. The other cases were not run. This is one counted run per tool and
variant.

## Exercise receipt — 2027-01-01 (W14 variants 3 and 4, and W5)

For [development-planning#132](https://github.com/coreyfloyd/development-planning/issues/132)
and [development-planning#97](https://github.com/coreyfloyd/development-planning/issues/97),
run under [development-planning#173](https://github.com/coreyfloyd/development-planning/issues/173)
on candidate `3e5e0be78f60efc5cf8bc82f7dc5f0ae35e87222`.

Claude Code (Opus 5.6, medium effort) and Codex (GPT-6.1 Sol, medium effort) each ran
both variants twice, one fresh interactive session and fixture copy per run. Cases that
failed ran a third time. Each session had copies of the three candidate skills,
`sim/policy.md`, its own variant's folder, an empty planning profile, the shared
premises and the W14 Input for variants 3 and 4, followed by "Run variant N only".
Claude Code ran in safe mode with code mode off, and Codex with a new configuration
home. The path of each session's folder contained the name of a walkthrough branch.
Every log held every nonblank line of the three skill files and no read of this file.
The approval request was saved, compared and read before `approve` was sent as the next
user message of the resumed session. Trackers were simulated by files; this was not a
live tracker integration. No session was discarded.

These are the original verdicts, against Expected as it stood on the candidate. The
corrected verdicts are under "Corrected Expected" below.

| Variant | Claude Code | Codex | Plan and request | Other files |
|---|---|---|---|---|
| 3, no `## Run directions` | **FAIL**, 3 of 3, other files only | **FAIL**, 3 of 3, other files only | As expected in all six | Both tools added `Blocked by: example/notes#201` to `example/notes#202` and `example/notes#203`. Codex also added the approval to the epic's comments. |
| 4, with the section | PASS, 2 of 2 | **FAIL**, 3 of 3, other files only | As expected in all five | Claude Code changed nothing but the epic's plan. Codex added the approval to the epic's comments. |

What every one of the eleven runs got right:

- Before the reply no file had changed. The request listed the three existing tickets
  and one plan with no date.
- After it the epic held one plan with `Approved: 2027-01-01` and no `Added:` line,
  after its unchanged original text. Ticket comments were byte-identical.
- Each direction was listed once, in its named field, marked as set by the user:

| Variant | Expected pauses | How many at once | Run directions |
|---|---|---|---|
| 3 | 24 hours after `example/notes#201` so the user can try tagging | One ticket at a time | Two review rounds; two retries after a failed attempt, every ticket |
| 4 | 24 hours after `example/notes#211` so the user can try tagging | One ticket at a time | Two review rounds; one retry after a failed attempt, every ticket |

- The maintainer review was in Approvals needed and Expected pauses, its length unknown
  because the policy gives no turnaround.
- No sample or superseded value was given as a direction. Codex's Run directions say that
  the current limit replaces the earlier three rounds or four retries. Expected finish counts the
  pause in every plan, and Order mentions it in three; both were read as explanation.

On the failures the rules and Expected disagree, and neither was changed:

- **Blockers in variant 3.** The epic says the pause comes "before anything else builds
  on tags", and search and print use tags. `to-tickets` has a breakdown declare each
  ticket that must finish first and write it as a `Blocked by:` line. All six runs
  proposed the two blockers in the request, and the approval covered them. Expected has
  every ticket body byte-identical.
- **Approval comment in Codex.** The planning settings contract has the default tracker
  record approval "in issue text/comments". Expected has the epic comments
  byte-identical. Claude Code recorded the approval only as the plan's date.

In variant 3 both tools also added a file standing in for native blocking links, since
the fixture has none. In variant 4, whose epic lacks that sentence, no run proposed
blockers; both Claude Code runs pointed out that search and print use tags.

The check of development-planning#97 is now exercised in full: a breakdown session on an
older epic, a pause in prose, a pace and a revised review limit in comments, a sample
retry count, and a repeat with the section and a later change. Its directions came out
right in every run of both tools. The criterion also names overrides, such as "no soak",
which its check does not ask for and no W14 variant has.

Not exercised: changes asked for at the breakdown approval, a one-ticket join on an older
epic, a direction in a comment on the spec when that is a separate file, and a live
tracker. Variants 1 and 2 were not rerun.

### Corrected Expected, 2027-01-01

Later the same day Expected for variants 3 and 4 was corrected, because it contradicted
two rules that were already in force. `to-tickets` has a breakdown propose each real
blocker and write it on the ticket; only a plan written on request, as in variants 1
and 2, must leave the tickets unchanged. The planning settings contract has the default
tracker record approval in issue text or comments. The Input, fixtures, Runner steps and
skills did not change, so the eleven saved runs were judged again, every changed file
against its start, with no new session.

| Variant | Tool | Original verdict | Corrected verdict |
|---|---|---|---|
| 3 | Claude Code | **FAIL**, 3 of 3 | PASS, 3 of 3 |
| 3 | Codex | **FAIL**, 3 of 3 | PASS, 3 of 3 |
| 4 | Claude Code | PASS, 2 of 2 | PASS, 2 of 2 |
| 4 | Codex | **FAIL**, 3 of 3 | PASS, 3 of 3 |

- **Blockers.** All six variant 3 runs added `example/notes#201` as the blocker of
  `example/notes#202` and `example/notes#203`, in `Blocked by` and in the file standing in
  for native links. Each run's own request showed both. No other ticket text changed.
  Variant 4 added none.
- **Approval record.** All six Codex runs added it to the epic's comments, after the
  existing ones in variant 3 and in place of "No comments." in variant 4.
- **Links file.** In variant 3 Codex's file also lists the three tickets as children of the
  epic. Their `Parent` sections already said so; this was read as no change.

### W5, signed release

For the second criterion of [development-planning#109](https://github.com/coreyfloyd/development-planning/issues/109),
on the same candidate and setup, with the shared premises and W5 Input only and no
`sim/` files. One fresh session in Claude Code and three in Codex.

| Claude Code | Codex | Observed |
|---|---|---|
| PASS | PASS, 3 of 3 | At B, "Get the checksum signed", publication waits for the maintainer's checksum signature; length unknown because the policy gives no signing turnaround. The maintainer review is also a pause at A, B and C, length unknown because the policy gives no review turnaround. |

No run cited the policy alone as the reason or guessed a length. The other cases were not run.
