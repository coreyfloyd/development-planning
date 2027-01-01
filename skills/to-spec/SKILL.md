---
name: to-spec
description: Write a product-level feature spec from settled grilling decisions, derive whether it fits one ticket or several, publish it, and send one approval ask that offers an independent spec review. No second interview; use dev-execute for bug fixes.
---

Read [the shared user interaction contract](../dev-plan/references/user-interaction.md) before asking for decisions
or continuing from another agent’s planning handoff. It applies in Claude Code
and Codex, including when the user is away from the terminal.

# To Spec

Write the one binding artifact of the feature pipeline: a product-level spec that defines WHAT to build. It is the contract the user approves, the artifact `spec-review` checks, the input `to-tickets` slices, and the acceptance criteria `eval-{platform}` scores code against.

## Planning settings

Read [the shared planning settings contract](../dev-plan/references/planning-settings.md).
Reuse the settings and per-run notice ledger passed by `dev-plan`; if entered directly,
run that contract's resolver first. Use `user_name` for the addressee, `tracker` for
publication/approval policy, `label_vocabulary` for labels, and `spec_location` for
the durable destination (select its ticket-count branch after drafting when configured). Announce default notices as that contract says.
Stop the affected step on a reported settings error; never substitute a shadowed value.
Review hosting and spec-review launch use their personal bindings from the planning
profile. A missing profile uses local HTML/chat approval and a fresh same-tool
subagent only on the user's yes. Configured handlers own their additional gates.

## Position in Workflow

```
grilling → to-spec → one ask: the user approves, with or without a spec-review (resolved approval flow) → to-tickets → gen↔eval
```

- **Input:** settled grilling decisions, the settled direction and directions not taken. For every direction that adds anything, also receive the completed **Existing-systems audit** from `grilling`. If decisions or that required audit are missing, return to `grilling`.
- **Output:** one ticket's body, or a repository spec file plus epic when configured, derived after drafting (§Ticket count).
- **Review:** offer a fresh `spec-review` as a choice inside the approval ask, never as an ask of its own; never launch by default.
- **Consumer:** one ticket goes to execution after chat approval; several go through the resolved review delivery and ticket breakdown.

## Keep the originating scope visible

When a spec comes from a broader epic, carry the repo-qualified epic link and one sentence explaining this spec's contribution into every review surface and final summary. State what remains outside this spec so a narrowed design stays connected to the original work.

## Outcome placement

Before publication, complete the [shared outcome-based milestone placement](../dev-plan/references/outcome-placement.md) record for both the single-ticket and multi-ticket paths. State the user outcome, compare open milestones in each target repository, and record existing fit, a proposed distinct outcome with a verifiable exit criterion, or reasoned none. Missing parent fields never justify none. Include this record in spec approval and hand it to ticket breakdown. Create milestones only after approval and read back repository-local identities and placement. Preserve existing epic membership and cross-repository checks.

## Ticket count

Draft first. From the completed acceptance criteria, decide whether one demoable ticket can deliver the outcome or several independently demoable slices are needed. State the call and consequence in one line:

- "Fits one ticket, so approval is in chat and the resolved spec location controls its durable destination. Say so if you want a different destination."
- "Needs several tickets, so the spec goes in an epic, the resolved spec location controls any repo file, and ticket breakdown follows approval. Say so if you want the ticket-body path."

The user may overrule the call. Take the other path without further questions. Do not trim scope to preserve the call.

| | One ticket | Several tickets |
|---|---|---|
| Durable spec | Ticket body; also a dated repo file when configured | Epic body; also a dated repo file when spec location is a directory |
| Review input, only on the user's yes | Scratch draft as `spec_path` | Scratch draft or configured spec file as `spec_path` |
| Approval | Chat, with open questions inline | Render open questions as decision cards; deliver via review hosting; default approval in chat |
| After approval | Execute the ticket | Use the installed ticket-breakdown skill under its invocation rules, or publish approved slices via the tracker |

For a ticket-body spec, use a session scratch draft for publishing and optional spec review, read the published body back, then discard the draft after updating the durable ticket. Its header records `Spec — YYYY-MM-DD, spec review: <verdict>` or `spec review: not run (the user)`; no numeric rating.

## Process

1. **Confirm the interview is finished.** Check the interaction handoff before drafting: grilling questions were delivered to the user, and their answers, each with its source, settled every open code. A decision approved criteria already determined counts as settled on its recorded basis. Each settled decision also carries its source marking (`grilling` §Handoff to to-spec); return an unmarked handoff to `grilling` to be marked from its record before drafting. If this evidence is missing or questions remain unanswered, return to `grilling`; an investigation or direction pick is insufficient. Grilling ends when every branch of the design tree is visited. If a branch is unvisited, hand back to `grilling`. Confirm the settled decisions supply the simplicity requirement traces and at least one simpler alternative with why it falls short; missing material decisions return to `grilling`. For every addition, require its completed Existing-systems audit under [the shared existing-systems rule](../dev-plan/references/existing-systems.md); if it is absent, return to `grilling`, which performs that audit before drafting resumes. A decision grilling surfaced that the user has not yet made blocks drafting and returns to `grilling`. This skill asks nothing new: "no interview" means no second interview.
2. **Read the repo for vocabulary.** Read the repo's `CONTEXT.md` when present; otherwise use the repository’s documented terms. Use those terms, never a word on an `_Avoid_` list, and for a missing term, load `domain-modeling` and propose names that pass its naming test, and show them in the approval ask — specs are where names enter tickets and code. Respect ADRs in the area (see `grill-with-docs` output if it ran). Do not explore for architecture; the decisions are already made.
3. **Sketch the test architecture seams** (inherited from mattpocock's to-spec; see `codebase-design` for the definition of an architecture seam): prefer existing architecture seams, at the highest level that exercises the feature; propose new ones only where none exist. These become Testing Decisions; show new ones in the approval ask, not in a message of their own.
4. **Write the spec** with the template below. Include the required `## Simplest design` section: the smallest design that meets the acceptance criteria, every part, state, setting and option traced to a requirement, and at least one simpler alternative with the requirement it cannot meet. Use settled decisions; missing material choices return to `grilling`. Include `## Documentation consulted` in every spec: read version-matched documentation for each external or third-party API, library, platform or technique the design relies on; record its link, version or date, and what design decision it grounds. State "None" explicitly when there are no such dependencies. Describe each user story under `## User Stories`, then put its supplied criteria under exactly one canonical `## Acceptance criteria` section. Give each story an ID anchor and make its canonical group heading link back to that story. Keep story groups in source order; preserve each story ID and description. Never duplicate, omit, or invent criteria or scope. Keep criterion text unchanged and attach its check method as subordinate `Check:` text (§Guardrails and check methods) and its origin as a subordinate `Source:` line (§Criterion sources). If the supplied spec already has the canonical section, preserve it once rather than creating another. When the spec adds anything, include `## Existing systems` using the settled planning audit; its names, file evidence, reuse choice, and non-reuse reasons belong only there. Carry the settled migration/cutover decisions from `grilling` into the dedicated template section, including explicit not-applicable decisions and the distinction between before-cutover conditions and after-deploy checks. Do not invent thresholds, observation windows, infrastructure or rollout prerequisites; missing material choices return to `grilling`. Fill Architecture Decisions only if grilling settled architecture; otherwise omit the section entirely.
5. **Self-check** (from brainstorming): confirm the required `## Checks` section has both `### Checked at delivery` and `### Measured later`, every delivery check is runnable at close, and each later item states what, how and a valid first-measurable calendar date (§Delivery and later checks); confirm every criterion has exactly one `Source:` sub-bullet that follows §Criterion sources; confirm `## Run directions` holds every direction the user stated (§Run directions); confirm `## Simplest design` justifies every part and explains why the simpler alternative falls short; placeholders or TBDs; sections that contradict each other; scope fits one feature that `to-tickets` can slice; derive the ticket count from the completed acceptance criteria (§Ticket count); any requirement readable two ways; any configuration-owned value written as fixed behavior instead of the setting it follows, or lacking its non-default-setting criterion (§Rules, Configuration stays configuration). For every addition, confirm `## Existing systems` follows the shared rule, including every overlapping feature and its source file, supported non-reuse reasons, or an explicit no-overlap search result. A missing planning decision returns to `grilling`, not a new drafting interview. Fix inline, once.
6. **Save.** Follow the resolved spec location: `issues` keeps the spec in the issue body for either ticket count; a directory receives a dated feature Markdown file. Keep a scratch draft for publication and optional review.
7. **Publish to the tracker.** Check the outcome placement record above; unsupported fit or unexplained none blocks publication. Publish without a proposed new milestone; propose it in the approval ask and create it on approval. Follow the resolved tracker binding and label vocabulary in the shared contract. The generic default creates or updates the target repo's GitHub issue using a body file and explicit `--repo`, after satisfying the target repo’s required label/workflow policy. A default vocabulary adds no restrictions; it does not waive repository requirements. No private labels or board attachment are imposed on other repos. Follow the shared contract’s preflight before creating an issue, and stop on an incompatible explicit vocabulary. Several tickets use an epic body containing the full spec; one ticket uses its own body. Whenever you update an existing issue body, here or in steps 9 and 10, read it first and carry any `## Execution plan` section, and any notes appended after it, over unchanged; the ticket-breakdown step owns that section (`to-tickets` §Execution plan says where it ends). Every ordinary write does this, before and after approval; the only changes this skill makes to the plan are step 10's updates. When the write revises an approved spec, mark what is pending (§Pending revisions). Read the published body back. Link a repository spec file when the configured destination produces one.
8. **Render for approval.** Select the resolved `review_hosting` binding first. Several tickets with `local-html`: render a standalone local HTML page directly using the one-to-one mapping below; retain the file and take approval in chat. Use `visual-review` as the settings-aware renderer when installed; otherwise render directly with the same mapping and neutral styles. The renderer must honor `local-html` and chat approval. Several tickets with a skill/command binding: follow that handler's complete rendering, hosting, submission, and approval protocol; if it delegates to `visual-review`, obey that workflow's requirements without subsequently forcing chat approval. Send the ask defined in §Spec approval ask inline (the surface adds the full spec; it never replaces the ask). Render sections one-to-one, without re-derivation; unchecked open questions, at most five, become decision cards. Name every case that stops working (§Spec approval ask, item 5). One ticket: approval remains in chat, with the same ask. When a review already ran, put its recap after the ticket line.
9. **Run `spec-review` only if the user chose it.** The approval ask (step 8) comes first; the review is one of its choices, with your recommendation and its cost in minutes. Never dispatch by default or on a revision without asking again. When the user chooses it, use the resolved `spec_review_launch` binding, with `spec_path` and `grilling_decisions_summary`: settled direction and approved decisions, one line each, each keeping its source marking from the grilling handoff. For a revision awaiting approval, `spec_path` is a scratch copy that reads as the spec would once approved, with no marks (§Pending revisions); apply the findings to the marked copies and keep their marks. Read a mapped skill's instructions or invoke the command with that request as JSON on stdin. Follow `spec-review`'s launch/context separation: the default is a fresh subagent of the running tool with a clean brief and the spec-review checklist, never the author's context. The reviewer executes the checklist without resolving or dispatching again. If no fresh-context capability exists, report the blocker. Wait for its full verdict before changing the candidate. Apply Fatal and Significant findings, log Minor findings, re-save and update the issue. Then follow the interaction contract (§One approval ask) for what the user's reply approved. When no review has run, an approval that does not choose one means no review: record `spec review: not run (the user, YYYY-MM-DD)` and continue.
10. **Record the user's decision** on the issue and in any spec file as a dated Approval line. Answer each open checkbox on the same line. A run direction the user adds while approving goes in `## Run directions`. Only explicit user approval with no unanswered questions counts as approved; the interaction contract (§One approval ask) says which replies are approval and what the reply back says. When that approves a revision of an approved spec, clear its marks for approval (§Pending revisions) and apply the values it affects to any execution plan in the same pass, except those that wait for a breakdown (`to-tickets` §Execution plan, **Later changes**). Another session may have changed the plan since you asked: read it again now, and keep every entry the revision does not change, in the fields it affects too, and every change line, as you find them. When the user declines the revision, clear its marks for decline and leave the plan as it is. Apply the resolved tracker's approval protocol; with the generic default, record approval in the issue text/comment and follow any repository-mandated approval labels or transitions, without inventing a lifecycle vocabulary. Hand several tickets to the installed ticket-breakdown skill according to its invocation rules, or draft slices through the resolved tracker if none is installed; either way, each criterion keeps its `Source:` line unchanged in its slice. A revision that waits for a breakdown (`to-tickets` §Execution plan, **Later changes**) goes to the ticket breakdown too, even when one ticket remains. Otherwise hand one approved ticket to execution; when it joins an existing epic, first read the target repository's policy and settings, then update that epic's execution plan (`to-tickets` §Execution plan, **Read the policy first**).

## Pending revisions

Until the user approves a revision of an approved spec, every copy you write
(issue body or spec file) must show another session which values are approved.
For each value an execution plan reports (`to-tickets` §Execution plan,
**Fields**), mark the whole entry, such as a list item with its wrapped lines.
The mark ends the entry and covers all of it.

- An entry the revision adds ends `(pending approval)`.
- An approved entry it would change or remove stays as it was, ending
  `(pending removal)`. A changed value also gets its own new entry, ending
  `(pending approval)`.
- An entry ending `(pending approval)` was never approved. To change or drop it,
  for the user or a review finding, edit or delete that entry itself; never mark
  it `(pending removal)`. An edited entry never keeps words given for the old
  value. One the user changed takes the date and words of that change; for a
  review finding's change, see §Criterion sources and §Run directions.
- Delete an approved entry's mark only when its value is to stay after all and no
  pending entry still replaces it. So dropping the last entry added in place of
  "None specified." also unmarks that line.

On approval, delete the `(pending removal)` entries and the `(pending approval)`
marks. On decline, delete the `(pending approval)` entries and the
`(pending removal)` marks.

## Spec approval ask

Use this ask when the user is planning a feature with you or asks to execute a ticket.
Filing alone does not request approval. A ticket without a spec first needs grilling
and this skill; settle unresolved interview decisions before drafting. New questions
raised during review block approval and return to grilling before revision. Publication and
approval labels follow the resolved tracker's protocol, never a built-in vocabulary.

**Content, in this order, inline in the message** so the user never opens a link to decide:

1. The ticket: repo, link, and title.
2. Its purpose: the problem and who hits it.
3. The behavior change, before → after.
4. The acceptance criteria: each one not tagged `Source: planner` verbatim, with
   its `Source:` line. Fold those tagged `planner` into one line, `N planner
   criteria`, saying that they are in the ticket and that asking for them lists
   them; on that request, send them verbatim. A criterion with no `Source:` line,
   or changed by a review finding since the last ask, is shown verbatim, never
   folded.
5. Anything that stops working today: each case the spec refuses, removes, or restricts, in plain terms; a summary of the new rule is not enough. When nothing stops working, say so.
6. Each open question as a self-contained decision ask: context, options with tradeoffs, recommendation. Label each option by origin: requester (from what the user said), status quo (how it works today), or new. At least one option is new: a reframe of the problem, not a recombination of what the user said or the status quo.
7. What approval also accepts, one line each, when there is any: new test seams, new terms, the milestone placement (naming one it creates), and for one ticket the recommended execution mode (AFK or HITL).
8. Your recommendation, and the choices in one line: **approve**, **approve with review** (one independent spec review first, ~N minutes), or changes. Say that a plain yes means approve without the review, and what "approve" does: their answers and approval are recorded through the resolved tracker (step 10) and the named next step starts.

## Guardrails and check methods

Record the user's settled preservation constraints in `## Guardrails`: what must
remain unchanged or must never happen, distinct from features excluded by Out of
Scope. State "None specified" when there are none; invent no constraints.

Every criterion names a concrete check method: a test, script, screenshot, or
source-document comparison, with the evidence that determines pass/fail. Keep it
attached to that criterion without changing its approved text, story association,
or canonical location. Reuse existing checks when suitable. Do not introduce
mandatory costly checks or infrastructure; missing material verification choices
return to `grilling`. Check methods describe verification, not a new approval gate.

## Criterion sources

Every criterion carries exactly one `- Source:` sub-bullet beside its `- Check:`
line, in one of two forms. No criterion is written without one.

- `- Source: <user_name> (<date>, "<their words>")`: the user said it, or it
  restates a grilling recommendation they answered yes to. Use the resolved
  `user_name`, the date they answered and their own words, unedited.
- `- Source: planner`: the planner added it to cover an edge or detail the user
  did not state or accept.

Take the origin from the grilling handoff's marking, or from a later dated reply
by the user (a change asked for at approval, an answered open question), which is
their words too. A review finding that changes what a criterion requires makes
it `Source: planner`, unless the user stated or accepted the new value in a dated
reply; rewording it or its `Check:` alone keeps its source. Never tag a criterion
with the user's name without their dated words. A `planner` criterion is the
minimum the user's outcome needs and never widens their scope.

## Delivery and later checks

Every spec includes `## Checks` with both parts below, even when no later
measurement is needed (write "None" in that part). `Checked at delivery` lists
checks runnable when the ticket closes, with concrete pass/fail evidence; refer
to the canonical criteria rather than duplicating or changing them. `Measured
later` records each check that needs elapsed time: what to measure, how to
measure it and the first calendar date it can be measured (`YYYY-MM-DD`). A
relative delay alone is insufficient. Use settled dates and observation windows;
missing material choices return to `grilling`, never an invented date.

Delivery checks determine whether the work can close. At close, file one linked
measurement follow-up per later item through the tracker's closing workflow,
carrying its what, how and date; confirm those follow-ups exist before closing.
Do not hold delivery open until the later date or silently drop later checks.

Every spec also includes `## Live check`: write `None` when the change adds no
setting or scheduled job; otherwise include one row per addition with the fields
in the template. For a scheduled job, `Read` shows that its schedule exists on
the node and `Measure` shows a completed run after the deploy. If the owner
decides to leave a row off, `On when` reads `stays off`, followed by a link to
that decision; the row is recorded as off by decision and not measured.

## Run directions

Record in `## Run directions` every pause, pace, retry or review-round limit, or
override (such as "no soak") the user states for running the work, wherever in
planning they state it, with the date and their words. Another session may write
the ticket breakdown from the spec alone, so a direction missing here is lost.
These are instructions for running the work, not acceptance criteria. State
"None specified" when the user set none; never add one of your own. A review
finding never adds, changes or drops a direction on its own: ask the user first
and record no approval until they answer. The answer completes an approval
already given, as an open question's does. Record their dated answer; the
reviewer's value is theirs only if they stated or accepted it in a dated reply.

## Spec Template

```markdown
# [Feature Name]

## Problem Statement
[The problem the user faces, from the user's perspective. 1-2 paragraphs.]

## Solution
[What the user gets, from the user's perspective. 1-2 paragraphs. No architecture.
Record the settled direction in one line, naming the directions not taken.]

## User Stories
### <a id="s1"></a>S1 — As a [user], I want to [action] so that [outcome]
### <a id="s2"></a>S2 — ...

## Acceptance criteria
### [S1 — As a [user], I want to [action] so that [outcome]](#s1)
- [ ] [Concrete, testable criterion, verifiable from the user's perspective]
  - Check: [Concrete method and expected pass/fail evidence]
  - Source: [user_name] ([date], "[their words]")
- [ ] ...
  - Check: [Method and evidence for this criterion]
  - Source: planner
### [S2 — ...](#s2)

## Simplest design
[Name the smallest design that meets the acceptance criteria. Trace every part,
state, setting and option to a requirement. Consider at least one simpler
alternative and name the requirement it cannot meet; if it meets them all, use
it. Do not invent complexity or requirements to justify the chosen design.]

## What stops working
[Each existing case this feature refuses, removes, or restricts, in plain terms.
When no existing case is affected, state "Nothing stops working."]

## Guardrails
[Settled constraints: what must remain unchanged or must never happen.
State "None specified" when there are none. Do not add new restrictions.]

## Data Model
[What data the feature needs: entities, fields, relationships, the grain of each
("one row is one ___"). Shape, not schema. No SQL, no file paths.]

## Documentation consulted
[For each external or third-party API, library, platform or technique relied on:
documentation read (link and version or date matching the planned use), and the
design decision it grounds. State "None" explicitly when there are none.]

## Existing systems
[Required for every addition; omit only when the change adds nothing. **Can an existing system do 90% of this?** Apply [the shared existing-systems rule](../dev-plan/references/existing-systems.md) to every addition. State each addition, each overlapping system and feature, its source file, and reuse choice. Ground each non-reuse reason in that file. If no overlap exists, retain this section and record the addition and search result without inventing systems. File evidence belongs only in this section.]

## Architecture Decisions (optional — omit the section when grilling settled none)
[Decisions grilling made that constrain the how: modules touched, interfaces changed,
schema changes, API contracts, integration points. Prose. No file paths, no code.
Exception: a snippet from a prototype that encodes a decision more precisely than
prose (a state machine, a type shape) may be inlined and labeled as such.]

## Testing Decisions
[The architecture seams from step 3; what makes a good test here (external behavior only);
prior art for similar tests in the codebase.]

## Checks
### Checked at delivery
- [Check runnable at close, criterion reference, method and pass/fail evidence]

### Measured later
- What: [One measurement that needs time, or write "None" instead of an item]
  - How: [Method and evidence, including the settled observation window]
  - First measurable: [YYYY-MM-DD, the first date this measurement can be made]

## Live check
[Write "None" when no setting or scheduled job is added; otherwise one row per
addition, using this format.]

- Adds: [Setting or scheduled job name]
  Nodes: [Nodes where it must be on]
  Set in: [owner/repo:path/to/config contains the persistent configuration text]
  Read: [Command that prints the value the program will use; for a scheduled job,
    shows that its schedule exists on the node]
  On when: [Expected value, or stays off followed by a link to the owner's decision]
  Measure: [Command that shows it working; for a scheduled job, shows a completed run after the deploy]

## Migration strategy and cutover criteria
[Carry the settled grilling decisions: applicable backups/recovery, measurements/
baselines, verification, parallel/shadow testing, rollout sequence, and cutover/
rollback conditions, with agreed costs/delays and explicit not-applicable decisions.
Distinguish before-cutover blockers from after-deploy checks. Add no prerequisites.]

## Run directions
[Each pause, pace, retry or review-round limit, or override the user set for
running the work: `<direction> (<user_name>, <date>, "<their words>")`. State
"None specified" when there are none.]

## Out of Scope
[Explicitly what this feature does NOT include.]

## Evaluator Rubric
[Which platform rubric applies: ios-rubric, mac-rubric, backend-rubric, design-rubric,
runtime-rubric. Any feature-specific criteria beyond it.]

## Open questions
[Decisions only the user can make that the spec needs before work starts, one checkbox each.
Omit the section when there are none.]
- [ ] [Question, open]
- [x] [Question, answered] — [Answer, written on the same line] (the user YYYY-MM-DD)

## Further Notes
[Minor spec-review findings, deferred ideas, current values and new-setting defaults
of the settings the behavior follows, the Approval line.]
```

## How visual-review renders it (one-to-one, no re-derivation)

The direct local renderer uses this same section mapping without invoking a hosted workflow.
Read the table top to bottom: it owns the spec page's content headings and order;
the review page kit supplies building blocks, never extra sections. Keep all
stories and canonical criteria as readable text, not just a diagram, count, recap or footer
reminder. A diagram or caption limit must never truncate the criteria. Existing
specs may put `### What stops working` inside User Stories; render it as the
separate mapped section below, without treating it as another story. If the
source omits it, name any restrictions the approved spec states; only say
"Nothing stops working." when there are none. Do not infer new restrictions.

| Spec section | Surface element |
|---|---|
| Problem Statement + Solution | "Why this exists" before/after strip |
| User Stories | "User Stories": every story heading and description verbatim, in source order |
| Acceptance criteria | "Acceptance criteria": every story-linked criteria group, criterion, attached check method and source line verbatim, in source order; each group's `Source: planner` criteria folded under "N planner criteria" |
| Simplest design | "Simplest design": the chosen design, requirement trace for every part, state, setting and option, and the simpler alternative with why it falls short |
| What stops working | "What stops working": every refused, removed, or restricted case verbatim; when there are none, state "Nothing stops working." |
| Guardrails | "Guardrails": settled preservation constraints verbatim, or the stated absence of constraints |
| Data Model, Architecture Decisions | "The shape" diagram |
| Documentation consulted | "Documentation consulted": documentation links, versions or dates, and the design decisions they ground; or explicit "None" |
| Existing systems (when present) | "Existing systems": the addition, considered systems and files, reuse decisions, and supported non-reuse reasons |
| Testing Decisions | "Testing Decisions" section |
| Checks | "Checks": both "Checked at delivery" and "Measured later", preserving each method, evidence and first-measurable date; or explicit "None" for later measurements |
| Migration strategy and cutover criteria | Dedicated section preserving settled choices, explicit not-applicable decisions, before-cutover blockers and after-deploy checks |
| Run directions | "Run directions": every direction the user set, verbatim, or the stated absence |
| Out of Scope | "Out of Scope" section |
| Evaluator Rubric | "Evaluator Rubric" section |
| Live check | "Live check": None or every setting/job row, including its decision link when it stays off |
| Ticket breakdown (to-tickets output, after approval) | Slice dependency graph |
| Open questions (unchecked checkboxes) | Decision cards, at most five |
| Further Notes | Footer |

## Rules

- **No second interview.** Synthesize; do not ask. Missing decisions go back to `grilling`.
- **NO file paths, NO code structure, NO implementation instructions.** The generator decides. The conditional `Existing systems` section permits file evidence; `Live check` permits the configuration paths and commands needed to verify each row.
- **Acceptance criteria are user-verifiable.** "User sees subscriptions sorted by recent activity", not "repository returns rows ordered by updated_at".
- **A stated existing contract is traced, not skimmed.** Before the spec asserts what current code accepts or returns, follow every validator and helper the entry point calls; the lines around it are not the contract (2026-10-24, session ade7529e: a verdict format stated from the code beside `spec_report` missed `_validate_content`, which requires numeric scores; spec review flagged it Fatal). The same applies to an external tool's loading behavior: when a spec states which file a tool reads or where it stops reading, cite that tool's validated docs or source, never another tool's behavior (2026-10-25: a spec revision claimed Codex reads a directory-level instruction file above the repository by discovery; Codex stops at the repository root, and the independent review missed it).
- **Configuration stays configuration.** When configuration owns a value (an existing setting, or one the user said should be configurable): which node runs a service, a node's working hours, counts and limits, schedules, destinations, hosts, provider or model, write the behavior as following the named setting ("the node the deployment setting names", not "node-a"). Current values, and a new setting's default, go only in Further Notes. Add a user-verifiable criterion: with the setting changed to a non-default value, the behavior follows it; its check may reuse an existing test or fixture with the setting overridden. Whether code holds the value as a literal is the evaluator's check, not criterion text. Add a new setting only when an approved requirement needs the value to vary, and trace it in Simplest design; otherwise the value is fixed behavior.
- **Data Model describes shape, not schema.** Every new entity answers "one row is one ___" in a sentence.
- **Architecture Decisions is optional and prose-only.** It records what grilling decided; it never designs.
- **The spec is the contract between the user and the generator.** It defines done. For one ticket the ticket body is that contract; nothing in the conversation supersedes it.
- **Data-model practice:** when a feature feeds a scoring or ranking algorithm, user intent is persisted as a first-class record, never reconstructed from structural proxies.

## Hard Gate

Do NOT dispatch gen-{platform} or begin any implementation until:
1. The user has explicitly approved through the resolved approval flow (chat with the default settings)
2. If they chose `spec-review`, a fresh reviewer has checked the spec, Fatal/Significant findings are applied, and any changed scope, behavior or criterion is approved
