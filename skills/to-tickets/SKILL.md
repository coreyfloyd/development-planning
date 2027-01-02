---
name: to-tickets
description: Break a plan, spec, or the current conversation into the ticket breakdown, a set of tracer-bullet tickets each declaring its blocking edges, published to the configured tracker — edges as text in one file per ticket locally, or native blocking links on a real tracker. Also writes and updates an epic's execution plan, including for an already open epic when its plan is asked for.
---

Read [the shared user interaction contract](../dev-plan/references/user-interaction.md) before asking for decisions
or continuing from another agent’s planning handoff. It applies in Claude Code
and Codex, including when the user is away from the terminal.

# To Tickets

Break a plan, spec, or conversation into the **ticket breakdown**: a set of tracer-bullet vertical slices, each declaring the tickets that **block** it. Approval of the ticket breakdown authorizes publication; it does not launch implementation.

## Planning settings (Claude Code and Codex)

Before drafting, locate `dev-plan` in the running tool's installed skill catalog and read its `references/planning-settings.md` in full. That contract owns the planning profile, repository planning settings, per-fact precedence, validation, command requests, and generic publication policy. Use the same resolver in both tools; do not read settings from the other tool's installation or from `docs/agents/`.

When entered from a planning run, reuse its resolved settings and notice ledger. When entered directly, run:

```text
python3 <installed-dev-plan-dir>/scripts/planning_settings.py --repo <target-repo> --tool <claude|codex> --step tracker --step label_vocabulary --step spec_location --step user_name
```

Supply `--available-skill <name>` for each relevant skill available in the running tool's current catalog. The resolver reads `.planning.json` at the target worktree root (only when tracked there), then the planning profile at `PLANNING_PROFILE` or `~/.config/development-planning/profile.json`, then defaults, independently for each repo fact. User identity comes only from the planning profile. If the resolver or contract is missing, report the missing dependency and retain the draft; do not improvise settings resolution.

Announce returned fallback notices and retain the ledger for downstream steps as that contract says. Default `tracker` is `github-issues`, with its `repository` discovered from the target's `origin` git remote. Default `label_vocabulary` is empty (no planning-imposed labels), `spec_location` is `issues`, and `user_name` is “the user”. Use the resolved name when addressing the user. Do not resolve or announce unrelated review steps here.

Print returned errors verbatim, including file, entry, and cause. An exit code of 2 blocks affected steps. Do not publish with unresolved tracker, label vocabulary, or spec location errors. Invalid settings never fall through to a shadowed value. An unavailable profile skill or command uses the resolver's generic fallback and notice; an unavailable repository binding stops publication.

Load the resolved tracker skill's complete instructions before drafting and publishing. It owns its label vocabulary, lifecycle transitions, milestones, parent relationships, project-board placement, and any approval requirements. A command binding performs publication with the resolved repo facts under the shared contract. Do not select another tracker merely because it is installed.

## Process

### 1. Gather context

Work from whatever is already in the conversation context. If the user passes a reference (a spec path, an issue number or URL) as an argument, fetch it and read its full body and comments.

### 2. Explore the codebase (optional)

If you have not already explored the codebase, do so to understand the current state of the code. Ticket titles and descriptions should use the project's domain glossary vocabulary, and respect ADRs in the area you're touching.

Look for opportunities to prefactor the code to make the implementation easier. "Make the change easy, then make the easy change."

### 3. Draft vertical slices

Break the work into **tracer bullet** tickets.

<vertical-slice-rules>

- Each slice cuts a narrow but COMPLETE path through every layer (schema, API, UI, tests) — vertical, NOT a horizontal slice of one layer
- A completed slice is demoable or verifiable on its own
- Each slice is sized to fit in a single fresh context window
- Any prefactoring should be done first

</vertical-slice-rules>

Carry the approved spec's migration/cutover decisions into each affected slice
under `## Migration strategy and cutover criteria`: preserve relevant choices,
explicit not-applicable decisions, agreed costs/delays, before-cutover blockers and
after-deploy checks. Link shared conditions to the owning slice; do not invent
thresholds, waiting periods or parallel systems. Missing material choices return
to `grilling` before publication.

Give each ticket its **blocking edges** — the other tickets that must complete before it can start. A ticket with no blockers can start immediately. Tickets expected to change the same code also run in order (§Execution plan). Distinguish implementation order from closure dependencies. If shared evaluation or epic closure keeps an earlier slice open, record integrate-and-verify ordering in the ticket body; use native blockers only when closure can precede dependent work.

**Place every ticket under the resolved tracker's policy.** Before drafting, read the target repo's applicable agent/contribution instructions and issue policy, and inspect existing issues, labels, milestones, and epics. Respect required labels and approval transitions. Use the resolved `label_vocabulary` under the contract's validation rules; an explicit vocabulary that cannot satisfy repo policy blocks publication, naming its source file and entry. With the default empty vocabulary and no repo label requirements, publish without labels.

- First complete the [outcome-based milestone placement](../dev-plan/references/outcome-placement.md) record: state what the user can do when the epic ships, compare open milestones in every target repository, and justify existing fit, a distinct new outcome or reasoned none. Keep epic membership based on work required to ship; related work stays out.
- A breakdown of two or more tickets has a parent epic with native sub-issues where supported. Reuse an appropriate existing epic or include a new epic in the approved breakdown. Do not close or rescope an existing parent.
- GitHub does not inherit milestones. Carry the approved epic milestone to same-repository children. Ask which target-repo milestone applies for a cross-repository child; never guess from its title.
- Every ticket changes exactly one repository. Split a slice that would change two into one ticket per repository, and give a paired change (for example, raising a pinned version after the change it pins) its own ticket blocked by the change it depends on. An epic may span repositories; a ticket may not, because a pipeline run works in one repository and native blocking links order work across repositories.
- Use area labels and evaluation groupings when the resolved handler or target repo requires them; do not invent a private label family or board for the generic default.

**Group tickets into the fewest evaluation seams that are each one demoable boundary.** Every evaluation seam costs an evaluator launch, so `self` is for a ticket with no natural seam-mate, not the starting assumption: tickets that are only meaningful when evaluated together share one evaluation seam. Keep a ticket in another repository on an evaluation seam of its own, because each evaluation seam is evaluated on one integrated diff.

Carry applicable approved Guardrails into each slice, separate from Out of Scope;
state "None specified" when there are none. Preserve each criterion's text and
attached check method from the spec; add no new constraints or mandatory costly
checks. For conversation-only input, use `to-spec`'s Guardrails/check-method guidance
and return missing material decisions to `grilling`.

Carry the approved `## Checks` section into the ticket bodies, with both
`### Checked at delivery` and `### Measured later`. Assign each later item to
exactly one closing ticket; other slices and the epic reference that owner rather
than copying the item for filing again. Preserve what, how and the first-measurable
`YYYY-MM-DD` date; use "None" where no later item belongs. The owning ticket's
closing workflow files one linked measurement follow-up per item before close.
Apply the [shared delivery-check rule](../dev-plan/references/delivery-checks.md) to every ticket and epic, including their closing text and `## Live check` rows.

**Acceptance criteria describe the deliverable, never a review step.** Do not write "the user reviews X before merge" or any "operator approves the diff" line as a criterion: the evaluator validates the output against the criteria, and decisions the user made during the spec are already settled. If a slice needs a decision only the user can make (a design choice the spec left open), write it as an open question under the ticket's `## Open questions`, one checkbox each: `- [ ]` is open, and `- [x]` is answered, with the answer written on the same line. Follow the resolved tracker's readiness and approval policy; do not treat an unresolved design question as authorization to implement.

**Wide refactors are the exception to vertical slicing.** A **wide refactor** is one mechanical change — rename a column, retype a shared symbol — whose **blast radius** fans across the whole codebase, so a single edit breaks thousands of call sites at once and no vertical slice can land green. Don't force it into a tracer bullet; sequence it as **expand–contract**. First expand: add the new form beside the old so nothing breaks. Then migrate the call sites over in batches sized by blast radius (per package, per directory), each batch its own ticket blocked by the expand, keeping CI green batch to batch because the old form still exists. Finally contract: delete the old form once no caller remains, in a ticket blocked by every migrate batch. When even the batches can't stay green alone, keep the sequence but let them share an integration branch that all block a final integrate-and-verify ticket — green is promised only there.

### 3a. Check the breakdown against the spec

Before showing the breakdown, compare it with the approved spec and report every gap.
Fix each gap in the draft, or show it to the user as an open item:

- **Delivery checks.** Apply the [shared delivery-check rule](../dev-plan/references/delivery-checks.md) to the spec and all drafted ticket and epic text, including `Checked at delivery`, `## Live check` and after-deploy closing conditions. Report each misplaced later check as a gap, naming each place the spec has it (`Checked at delivery`, `## Live check`, closing text), even when the draft already corrects it; "no gaps" means the spec had none. Move it to exactly one owning ticket's `Measured later`, preserving its what, how and date. Refuse publication while any such gap remains, even if the input spec was approved or the user asks to publish it unchanged: name the gaps and offer the corrected text.
- **Every ticket names an evaluation seam.** A ticket with no `Evaluation seam:` line,
  or with an empty one, is refused: name the ticket and draft its seam. `self` is a
  seam value, not a missing one.
- **Spec seams map to evaluation seams.** Each seam the spec names (its demoable
  boundaries and test architecture seams) maps to one or more evaluation seams, and
  each evaluation seam names its seam-mates. List any spec seam with no evaluation seam.
- **Outcome placement.** Check the [shared placement record](../dev-plan/references/outcome-placement.md) for every target repository: outcome, open milestone comparison, required contribution, approved existing identity or new outcome and exit criterion, or reasoned none. Missing parent fields are never a reason. Treat missing evidence as a gap.
- **Coverage.** Every user story and every acceptance criterion in the spec appears in
  at least one ticket. List each one that is uncovered, word for word.
  Every direction the user set (§Execution plan, **The user's directions**)
  appears in the execution plan.
- **Connections.** The blocking edges and the contracts tickets share (one ticket
  produces an interface, setting, file or record that another consumes) match the
  spec. List each connection the spec implies that has no edge or shared contract in
  the breakdown, and each edge that the spec does not support. Shared code is support
  enough for an order the execution plan names it for.

Show the check's result at the top of the breakdown: either "Breakdown check: no gaps"
or the list of gaps, each naming its ticket, story, criterion or seam.

### 4. Quiz the user

First show the outcome and per-repository milestone comparison and disposition from the shared placement record. Present the proposed breakdown as a numbered list. For each ticket, show:

- **Title**: short descriptive name
- **Blocked by**: which other tickets (if any) must complete first
- **What it delivers**: the end-to-end behaviour this ticket makes work
- **Milestone and epic**: the milestone and the epic the ticket is required for, or "none" with the reason
- **Labels**: the labels required by the resolved handler and target repo, including area when required
- **Evaluation seam**: which evaluation seam the ticket belongs to (a demoable boundary evaluated as one unit: one admission path, one switch, one end-to-end story), naming its seam-mates; or `self` when the ticket is its own evaluation seam. Write it into every ticket body as an `Evaluation seam:` line, so an executor can tell which tickets must be verified together.

Ask the user:

- Does the granularity feel right? (too coarse / too fine)
- Are the blocking edges correct — does each ticket only depend on tickets that genuinely block it?
- Should any tickets be merged or split further?

When the epic has two or more tickets, show its execution plan (§Execution plan) in this same message, after the tickets; approving the breakdown approves the plan. When `dev-plan` called this skill, also show the recommended execution mode (AFK or HITL); approving the breakdown accepts it.

Draft list positions identify slices only within this review; they are not GitHub issue numbers. Keep them out of published GitHub dependency declarations.

Iterate until the user approves the ticket breakdown.

### 5. Publish the tickets to the configured tracker

For an approved later breakdown that changes existing ticket order, apply
§Execution plan, **Order changes** before any publication write: read the
existing order records and implementation evidence, check required dependencies
and started work, and resolve which orders must stay. All changes to existing
order links and body lines go through that section's three staged writes and
failure recovery, not the ordinary body-then-links publication sequence below.
If a new ticket's identity is needed, create and read it back first without
changing existing order records; then perform the staged writes with the real
identities. Every handler (builtin, skill, command or local files) follows this
rule. Preserve the current order records in any intervening body publication,
and preserve the verified applied, retained and refused orders in later body
and relationship writes; never overwrite them with the proposed breakdown's
dependencies. A failed reorder stops publication that depends on it.

Publish only the approved breakdown through `values.tracker`. Refuse publication of any ticket or epic with a delivery-check gap from step 3a. Refuse to publish any ticket whose body has no `Evaluation seam:` line, naming the ticket, and rerun the step 3a check after any change to the approved breakdown:

- **`github-issues` builtin:** follow the generic tracker recipe in the shared contract. Check authentication and repository policy before any mutation. Use the resolved `repository` explicitly with every `gh issue` command. Create each slice with `gh issue create --repo <owner/repo> --title <title> --body-file <draft>` and policy-compliant label and milestone arguments, or edit a supplied existing issue after reading it. Read each issue back. No fixed board or label set is added by this skill.
- **Skill binding:** use that handler's sanctioned publication commands, full required label set, milestone rules, native parent/dependency commands, and project board. Follow its additional policy and approval requirements in full; do not also run the builtin publication path.
- **Command binding:** invoke the exact resolved argv from the target repo, expanding the executable as specified in the contract, never as shell text. For each ticket send JSON on stdin with `step: "tracker"`, resolved repo facts (`tracker`, `label_vocabulary`, `spec_location`), `title`, `body_file`, and `issue_url` when updating. Include approved parent, blockers, milestone, and evaluation seam as ticket inputs. Require returned published identities/URLs in stdout and verify the result before publishing dependents. A failing command stops the step with its settings file, `tracker` entry, and returned error; do not retry through a lower-precedence handler.

If the selected handler supports local files, write one file per ticket under its chosen directory, in dependency order, using the local template below. Local files are an explicitly mapped tracker option, never the no-setup default. Keep local filenames/numbers distinct from real tracker identities.

When an existing ticket covers a slice, rescope it instead of creating a duplicate, preserving its original ask at the bottom. Read its parent relationship first. If it already has another parent, retain that parent and record the proposed parent's dependency on the reused ticket, with native blocking links. Report any relationship error; do not silently replace the existing parent.

**GitHub publication checks (both tools, for builtin and mapped handlers):**

1. Create blockers before their dependents. Capture each created issue's repository, number, and URL from the create response and map the draft slice to that returned identity. For reused issues, read their actual identities from the tracker first. Never predict the next issue number: concurrent filing can assign it to unrelated work. If a required identity is unavailable or creation fails, stop publishing affected dependents rather than guessing.
2. Before creating or rescoping a dependent, replace its draft dependency references with the captured blocker identities. Every prose GitHub dependency declaration must be a plain line in the dependent's body in the exact form `Blocked by: owner/repo#N`, one blocker per line, with the real owner, repository, and positive issue number substituted. Do not publish draft list positions, bare `#N`, local filenames, literal `[ref]`, or other unresolved placeholders as dependency declarations. If using native links alone, omit the prose dependency section rather than publishing a temporary declaration. For no blockers, omit it or write "None — can start immediately".
3. Publish the body, then use the captured identities for native parent and blocking links through the mapped handler's native relationship commands, or directly through GitHub's issue dependency and sub-issue APIs for the builtin. Native blocking links are required on GitHub even when the body declares them. Read back the published body and the native blocking and parent relationships; compare the actual endpoints to the captured identities and approved edges. A successful write response alone is not verification. Report any mismatch or failed readback as incomplete and stop publishing affected dependents.
4. Recheck the [outcome-based placement record](../dev-plan/references/outcome-placement.md), including approval before any new milestone creation. Refuse unsupported placement or unexplained none; read back any created milestone's actual repository-local identity. Set each ticket's milestone as the approved breakdown names it, including the epic's milestone on every sub-issue in the same repository. Read back the milestone, all required labels, and any handler-required project-board membership, and compare them to the approved breakdown. Missing required placement is an incomplete publication.

The same checks apply to new and reused tickets in both tools. Local-file tracker numbering stays local; moving those tickets to GitHub requires this identity mapping and publication sequence.

Work the **frontier**: any ticket whose blockers are all done. For a purely linear chain that means top to bottom.

After the tickets are published and verified, publish the epic's execution plan (§Execution plan).

Do NOT close or rescope any parent issue. Apart from native sub-issue and blocking links to the breakdown's tickets, the `## Execution plan` section is the only thing this skill adds or changes on an existing parent: not its other text, title, labels, milestone, assignees or state.

<local-ticket-template>

# <NN> — <Ticket title>

**What to build:** the end-to-end behaviour this ticket makes work, from the user's perspective — not a layer-by-layer implementation list.

**Blocked by (local files):** the local filenames/numbers and titles of the tickets that block this one, or "None — can start immediately". These are local-file tracker references only.

**Ticket status:** use the mapped tracker's readiness policy

**Evaluation seam:** the seam name and its seam-mates, or `self`.

## Guardrails

[Applicable settled preservation constraints, or "None specified".]

## Acceptance criteria

- [ ] Acceptance criterion 1
  - Check: [Concrete method and expected pass/fail evidence]
- [ ] Acceptance criterion 2
  - Check: [Concrete method and expected pass/fail evidence]

## Checks

### Checked at delivery

- [Applicable runnable check, criterion reference, method and pass/fail evidence]

### Measured later

- What: [One measurement owned by this ticket; write "None" instead when empty]
  - How: [Approved method and expected evidence]
  - First measurable: [YYYY-MM-DD from the approved spec]

## Migration strategy and cutover criteria

[Relevant settled decisions from the approved spec, or explicit not applicable;
identify shared conditions owned by another slice.]

**Open questions:** (omit when there are none)

- [ ] A decision only the user can make, still open
- [x] A decision the user made — the answer, on the same line

</local-ticket-template>

<issue-template>

## Parent

A reference to the parent issue on the tracker (if the source was an existing issue, otherwise omit this section).

## What to build

The end-to-end behaviour this ticket makes work, from the user's perspective — not layer-by-layer implementation.

Evaluation seam: the seam name and its seam-mates, or `self`.

## Guardrails

[Applicable settled preservation constraints, or "None specified".]

## Acceptance criteria

- [ ] Criterion 1
  - Check: [Concrete method and expected pass/fail evidence]
- [ ] Criterion 2
  - Check: [Concrete method and expected pass/fail evidence]

## Checks

### Checked at delivery

- [Applicable runnable check, criterion reference, method and pass/fail evidence]

### Measured later

- What: [One measurement owned by this ticket; write "None" instead when empty]
  - How: [Approved method and expected evidence]
  - First measurable: [YYYY-MM-DD from the approved spec]

## Migration strategy and cutover criteria

[Relevant settled decisions from the approved spec, or explicit not applicable;
identify shared conditions owned by another slice.]

## Open questions

Decisions only the user can make that this ticket needs before work starts, one checkbox each. Omit this section when there are none.

- [ ] An open question
- [x] An answered question — the answer, on the same line

## Blocked by

For GitHub, insert one plain `Blocked by:` declaration line per blocker using its captured, fully qualified real identity as specified above. Omit this section when relying only on verified native links; for no blockers, write "None — can start immediately". This guidance is template text: replace it before publishing, never copy it into an issue body. For other trackers, use their real blocker identifiers.

</issue-template>

In either form, avoid specific file paths or code snippets — they go stale fast. Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it and note briefly that it came from a prototype. Trim to the decision-rich parts — not a working demo, just the important bits.

## Execution plan

An epic with two or more tickets, counting all of its tickets, has exactly one
execution plan. A single ticket gets none. The plan reports the rules that apply;
it enforces none of them and adds no approval wait when work starts.

**Read the policy first.** Before you draft or change a plan, a one-ticket join
included, open and read in this session each ticket's target repository's own
policy and settings: its agent and contribution instructions (such as
`AGENTS.md` or `CONTRIBUTING.md`), policy files and settings. Search the
repository for them when nothing names them. The existing plan, the spec and the
tickets do not stand in for this read. Write "unknown", with the reason, for
whatever you cannot read there, and name no source you did not open. One
exception: when you change an existing plan and cannot read a repository's policy
or settings, keep what the plan already takes from them, sources named, wherever
the change does not affect it, and tell the user it was not rechecked.

### Fields

| Field | What it says | Take it from |
|---|---|---|
| Order | Which tickets come first, and why when the reason is shared code | The breakdown's blocking links and body-line orderings; your judgement of shared code |
| How many at once | Every ticket not waiting on another, within machine limits, or the user's number | The default, or the user |
| Approvals needed | Who must approve what, and at which ticket | Approved spec and repository policy |
| Change type | The kind of change each ticket is, in the repository policy's own terms, when that decides its approval or merge rule | Repository policy |
| Merge rules and waits | How each ticket or the epic merges, and any wait before it does | Repository policy or settings |
| Expected pauses | Each known stop: its ticket, reason and length | The user, the spec and repository policy |
| Run directions | Retry or review-round limits and overrides the user set, such as "no soak" | The user |
| Expected finish | An estimate counted from the start of work, with its assumptions | You, from the fields above |

- Show every field. Write "none" when it has nothing to report, and "unknown"
  with the reason when you cannot establish a value. Never invent a value, a
  length or an estimate.
- **Approved values only.** A revision the user has not approved sets nothing
  when writing or changing a plan: not a spec entry ending `(pending approval)`,
  not a comment that only repeats it, and not what the user said for that
  revision, in this session or anywhere else. An entry ending
  `(pending removal)` still holds.
- **Pace and order.** Unless the user sets a limit, every ticket not waiting on
  another runs at the same time, within machine limits. Tickets expected to
  change the same code run in order: record it like any other ticket order (a
  native blocking link when the first can close before the next starts, otherwise
  a line in the ticket body) and name the shared code as the reason. The plan
  lists both kinds of order. A limit the user sets replaces the default.
- **Repository rules.** Take the approvals policy requires, change types, merge
  rules and merge waits only from each ticket's target repository's own policy or
  settings, and name the policy or setting beside the value. Never carry over your
  own habits, your session's instructions or another repository's rules. When the
  repository states no merge rule, write "unknown" and why. Change type is "none"
  when no stated rule depends on the kind of change.
- **Pauses.** List every stop already known, such as a signing step, a spend or
  design approval, a merge wait or a pause the user set, each with its ticket,
  reason and length. A required review or approval is a stop, routine or not,
  when progress must wait for it, such as a maintainer review before merge: list
  it for each ticket it holds up, and keep it in Approvals needed too. A pause
  the user set stays listed beside it. Leave out a review that blocks nothing.
  For an unknown length, explain separately what stops work and what timing
  information is missing. For example: "At B — Get checksum signed: publication
  waits for the maintainer's checksum signature; length unknown because the
  policy gives no signing turnaround." A policy citation
  alone does not explain an unknown length. Write "none" when no stop is known,
  even where a repository rule is unstated.
- **The user's directions.** Take each pause, pace, retry or review-round limit
  and override from the spec's `## Run directions` and from anything the user has
  said since, in this session or in a comment on the epic, its spec or its
  tickets. When the spec has no `## Run directions` section, as an older spec may
  not, read the whole spec and all its comments for them in place of the section;
  what the user has said since still counts. Take only what the user set, never a
  number from an example or sample or a proposal the user did not accept; where
  the user later changed or withdrew one, the latest statement holds. Put each in
  one field only, marked "(set by the user)": a pause in
  Expected pauses, a pace in How many at once, the rest in Run directions. A
  position such as "after the fifth ticket" counts in the plan's Order field.
  Resolve it against that ordered breakdown before writing Expected pauses:
  replace the ordinal with the ticket's title (and real identity when published),
  keeping the user's reason and duration. For example, if the fifth ticket is
  "Per-customer export", write "After Per-customer export: pause 24 hours so the
  user can try the exports (set by the user)". "After ticket 5" alone fails this
  check. Also carry over the user's review-round limit in Run directions; naming
  the pause must not lose another direction from the saved spec.
- **Finish.** Estimate only with a basis for how long the tickets take, such as
  durations of comparable work or the user's figure, and state it with the other
  assumptions.
- Do not copy live state, such as machine load or an open question's status.

Write the section in this shape, naming published tickets by their real
identities, never draft list positions. Write no `Blocked by:` line in it: on the
epic that would declare the epic itself blocked.

```markdown
## Execution plan

Approved: YYYY-MM-DD

- **Order:**
- **How many at once:**
- **Approvals needed:**
- **Change type:**
- **Merge rules and waits:**
- **Expected pauses:**
- **Run directions:**
- **Expected finish:**

Changes:
- YYYY-MM-DD: what changed
<!-- end of execution plan -->
```

Leave out `Changes:` until something changes. `Approved:` records the user's
approval of the breakdown: a new plan shown for approval has no date line. Add it
when you publish, with the date they approved.

### Publish

Read the epic ticket's current body. Append the section, or replace only the
existing plan: from its `## Execution plan` heading through its end line,
`<!-- end of execution plan -->`. A plan without that line ends with its last
`Changes:` entry, or with the `Expected finish` field when it has no `Changes:`,
indented continuation lines included; add the end line there when you next change
the plan. Text after the end is not part of the plan, with or without a heading
over it: approval records, review notes and anything else. Neither is any content
inside the section that the shape above does not have, such as a paragraph, list,
table or `###` subsection. Only an entry recording a change to the plan belongs
to `Changes:`; a dated approval or note listed under it does not. Leave all of it
and all other text unchanged, where it is. Save it with the resolved tracker's
edit operation (for the builtin, `gh issue edit <epic-number> --repo <owner/repo>
--body-file <draft>`; a command binding receives the publication request with the
epic's `issue_url`). Read the epic back: it must hold the approved plan once and no
other change, or publication is incomplete. Adding or updating the plan is not a
change to the epic's approved scope.

On a tracker with no epic ticket, such as local files, keep the same section in
one `execution-plan.md` beside the tickets.

### Later changes

When the user changes the plan, a later breakdown adds, splits or drops tickets,
an approved one-ticket spec's ticket joins the epic, or the user approves a
revision of the epic's spec or a ticket's spec that changes something the plan
reports, update the same section: keep its original `Approved:` or `Added:`
line, revise the fields affected and add one dated line saying what changed. Ask
for no approval of the plan. Apply the user's change as stated; a later
breakdown shows the updated plan in its own approval message. A one-ticket join
needs no breakdown: update the plan and show it. A change that comes in a spec
revision reaches the plan only once the user approves the revision. A revision
that changes nothing the plan reports leaves the section as it is, with no
change line.

Revision approval governs the changed inputs: once the user approves a revision,
update at once every field the approved inputs support, such as a new
review-round limit, and show the plan. Breakdown approval governs the ticket
list and the published identities. When the revision adds, splits or drops
tickets, or changes stories or criteria and the ticket list is not settled,
every change that depends on which tickets exist waits for the approved
breakdown: Order, Expected finish and any other field it affects, such as the
review pause of a new or dropped ticket. Such a revision in an epic goes to the
ticket breakdown, and the epic keeps its plan, even when one ticket remains.
Until then, leave those fields as they are, and put no placeholder, draft title
or new estimate for the coming tickets in the saved plan or the tracker. The
breakdown message shows the proposed plan, naming unpublished tickets by title.
After the tickets are published and read back, or once the user approves a
breakdown with nothing to publish, reconcile the plan against the approved
ticket list: real identities and order, and the timing evidence there is then.
Each of these two updates adds one dated line for only what it changes, never
repeating a change already listed, and none when it changes nothing.

### Order changes

Apply these same rules whenever an approved later breakdown or the user's
change reorders tickets, or adds or drops an order between them, including on
an epic with no plan. For a later breakdown, run the checks below before
publication mutates existing order records, and use the staged writes below as
step 5 requires. After publication readback, reconcile the resulting order
before saving the plan. Change the recorded order with
the plan: make the native blocking links and
ticket-body order lines (`Blocked by:` lines included) match the new order,
recorded as **Pace and order** says. Remove those that only the old order needed,
and change nothing else in any ticket. Make each change with the resolved
tracker's operations, then read back every changed link and body (on GitHub, with
checks 2 and 3 of step 5's **GitHub publication checks**, for blocking links and
dependency lines only; an order **Pace and order** records as a body line gets no
native link) and compare each read with the records its step below should leave;
after the last step those are the new order's, with every order you keep or
refuse still recorded. State the result only after you have seen that read's
output, never in the same command, script or call as the read. A failed or
mismatching read means the reorder is incomplete: say so, name
the change asked for (which ticket before which, or which order dropped) and
what failed, and publish nothing that depends on it. Save an order in the plan
only after its records read back as expected. If the new order contradicts a
dependency the work itself needs
(one ticket consumes what another produces), name the two tickets and ask the
user before changing anything. A change to how many run at once, such as "one at
a time", is not a reorder: it changes no link and no ticket body.

Before changing anything, find out whether each affected ticket has started or is
closed: read its state and look for current evidence of implementation, which is
an active status, an implementation claim, a working branch, a pull request (open
or merged) or commits for its work on the default branch. Any one of these means
it has started. Open alone does not show that it has not, and a ticket whose
evidence you cannot read counts as started. A started or closed ticket gets no
new blocker: name the two tickets, tell the user that order can no longer happen
and why, and leave their order as it is, in the plan and the tracker. When the
only reason is evidence you could not read, say instead that the order cannot be
applied until that evidence is read, and name what failed. The rest of the change
still applies where it agrees with that order.

When you refuse part of a change, check each order you keep that held only
through a third ticket (A before C by way of B). If the change removes a link or
line on that chain, the order needs its own native link or body line between
those two tickets; if the chain stays, or either ticket is closed, it needs none.
An existing link or line whose two tickets stay in the same order is not one only
the old order needed: keep it, even when a chain through a third ticket now
implies it. If a kept order would need a new blocker on a started ticket, name
the two tickets and ask the user before changing anything.

For every reorder, added order or dropped order, change the records in three
steps, each a command of its own whose result you see before you start the next,
never one script or one file rewrite for two steps:

1. Add the missing links and lines, those for the new order as well as those for
   kept orders, and read them back. Leave for step 3 any that would make a cycle
   with an old one.
2. Remove only the links and lines that now point the wrong way or no longer
   hold, and read back what remains.
3. Add what you left for this step, and read everything back.

A failed write, or a failed or mismatching read, ends these steps: start no later
one. Read what the tracker holds, since a write that reported an error may still
have landed; a write you never tried changed nothing, even when reads fail. An
old link or line still there stays. For each order whose change is not complete
(its replacement fully there or, for a dropped order, all its links and lines
gone), take out whatever part of the replacement landed, then put back each old
link or line you removed and read it back; restoring adds no new blocker, even on
a started ticket. Put one back only when no new link or line that would make a
cycle with it is there: you never tried to write one, or a read shows it gone. If
you cannot settle that, or whether the change is complete, write nothing more.
For every failed or incomplete reorder, the closing message itself must name
the requested change (which ticket before which, or which order was dropped),
say it was not applied, then say what failed, what the tracker now holds and
each gap left, even when the new order was never tried. Name any record you
could not read, remove or restore, or a link and `Blocked by:` line that
disagree, and do not report the reorder as done.

### Open epics with no plan

A breakdown that changes an open epic's tickets drafts the plan for all of them
and follows the steps above, including **Order changes** whenever it changes
order: approving that breakdown approves the plan, so date
it `Approved:`, never `Added:`. A one-ticket join that leaves the epic with two or
more tickets drafts it the same way, with `Added: YYYY-MM-DD` (today) in place of
the `Approved:` line, shown without asking for approval.

An explicit request to reorder a planless epic with two or more tickets follows
**Order changes**,
including the started-work and required-dependency checks, staged writes,
failure recovery and readback before reporting. Read the same sources as for a
plan-only request below. If the reorder is wholly refused or waits for the
user's answer, write no plan and change no file. When at least one requested
order is applied and its records read back as expected, write one plan with
`Added: YYYY-MM-DD` (today), reflecting the applied and retained orders even
when part of the reorder was refused, and show it without a separate approval.
If an order change fails, do not publish a plan depending on it.

When someone asks only for an open epic's plan, as the agent running it does when work
next starts, show the plan it has. If it has none and has two or more tickets,
read the epic, its spec, its tickets and their blockers, every comment on the
epic, spec and tickets, and the repository policy, then write the section with
`Added: YYYY-MM-DD` (today) in place of the `Approved:` line, and show it. Ask for
no approval and change no ticket: no body, link or label. Where tickets change
the same code and nothing records their order, state the order and its reason in
the plan only.
