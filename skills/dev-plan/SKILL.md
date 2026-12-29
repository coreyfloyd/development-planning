---
name: dev-plan
description: Feature planning pipeline — strawman → grilling → to-spec → optional spec review → approval → epic and child tickets. Use for new features; dev-execute owns approved-ticket execution and bug fixes.
---

Read [the shared user interaction contract](references/user-interaction.md) before asking for decisions
or continuing from another agent’s planning handoff. It applies in Claude Code
and Codex, including when the user is away from the terminal.

# Dev Plan — Feature Planning Pipeline

Produce one approved product spec and the tickets to execute. `dev-execute` owns execution.

## Planning settings

Before the interview, read [the shared planning settings contract](references/planning-settings.md)
and run its resolver with the target repo and the running tool's available skills.
Reuse the resolved settings and notice ledger throughout this run, including `to-spec`.
Address the user using `user_name`; without a planning profile, say "the user".
Repository facts resolve independently; invalid overrides stop the affected step.
The generic tracker publishes to GitHub issues from the target repo's git remote.
Review hosting and spec-review launch follow their personal settings bindings.

Read [the feature publication contract](references/feature-publication.md) before publication or execution handoff. It applies to every feature, including one implementation child.

## Pipeline

1. **Strawman.** Invoke `strawman` on every run, including when decisions already exist. Before drafting any direction that would add a module, service, controller, store, or process, ask whether an existing system can do 90% of the work. Record the systems considered, their files, reuse decision, and evidence-based reasons for non-reuse as the **Existing-systems audit**; send unresolved choices to `grilling`. Pass that audit through `grilling` and into `to-spec` with the settled direction and decisions. Then offer directions from existing context and settle the overall shape. If only one direction is sensible or the conversation settled it, use the two-line shortcut and proceed to grilling.
2. **Grilling.** Invoke `grilling` starting from that settled direction. Work the decision frontier until it is empty, including `grilling`'s migration/cutover decisions or explicit not-applicable decisions. Carry the delivered rounds, user answers and final shared-understanding confirmation in the interview handoff. Do not write a document here. Use `grill-with-docs` when ADRs and glossary entries need updating inline, preserving the grilling question protocol.
3. **Spec.** Invoke `to-spec` only after the interaction contract’s drafting gate passes, with the interview handoff, settled direction, directions not taken, and resolved decisions. It drafts without a second interview, then derives whether the acceptance criteria fit one ticket or several and states the consequence in one line. The user can overrule that call; take the other path without more questions.
4. **Optional spec review and approval.** `to-spec` asks once whether the user wants a fresh `spec-review`. Only their yes permits a fresh review through the resolved spec-review launch binding. Apply Fatal and Significant findings; log Minor findings. Every feature gets a parent epic containing its spec. One implementation child gets approval in chat; the resolved spec location determines whether a repo file is also written. Review delivery follows the resolved review-hosting binding. Use `to-spec` §Spec approval ask on either surface. Record their answers; record approval only with explicit approval and no unchecked open questions, using the resolved tracker’s protocol.
5. **Ticket breakdown when needed.** For several tickets, use the installed ticket-breakdown skill on the approved spec according to its invocation rules. If none is installed, draft independently demoable slices and publish them through the resolved tracker after approval. It owns vertical slices, acceptance criteria, native blocking edges and the epic's execution plan, which the user approves with the breakdown. For one implementation child, publish that child under the approved epic with the full criteria, Source lines, Guardrails and check methods; skip further slicing, not publication or native relation verification. A one-child epic has no execution plan. When joining a larger epic, update its execution plan (`to-tickets` §Execution plan).
6. **Execution handoff.** Choose AFK or HITL with the user and hand off to `dev-execute`. Open questions go back to the user before any execution slate. Refuse handoff until the feature publication contract passes against fresh tracker reads.

## Context before the interview

Optional competitor or UX research can precede planning when requested; `strawman` itself never researches the web. For UI features in a repo with `screen-design`, offer it before grilling.

For pricing, onboarding, or acquisition, use relevant domain material the user supplies during grilling.

## Tracker placement

Before publishing a ticket or epic, list the repository's open milestones and epics. Apply the [shared outcome-based milestone placement](references/outcome-placement.md): state the user outcome, compare open milestones in each target repository, use an existing required fit, propose a distinct outcome with a verifiable exit criterion only when warranted, or justify none. Create a milestone only after approval; empty parent fields never justify none. A ticket required to complete an existing epic becomes its sub-issue and carries its approved milestone in the same repository; cross-repository placement requires a local milestone decision. Membership means required to ship. Record ordering as native blockers. Respect the target repo’s required label/workflow policy as well as the resolved vocabulary. The default vocabulary adds no restrictions; an explicit vocabulary that cannot satisfy repo policy stops publication with its settings file and entry named. `/to-tickets` applies this to every slice.

## Harness architecture seams

An architecture seam serving both Claude Code and Codex harness payloads needs a pair of tickets, each built and tested by an agent native to that harness. Use any harness labels required by the resolved tracker. Pure logic without harness payloads needs no pairing. See `codebase-design` for architecture seam vocabulary.

## Hard rules

- Every feature has one approved scope, a recorded spec-review decision, a repo-qualified parent epic and at least one native child before implementation. Missing prerequisites hold execution; labels, titles and branch prefixes are not evidence.
- A split during implementation that preserves the approved scope adds children to the same epic and keeps one final main PR per repository. It needs no new scope approval. A change to the approved behavior still follows the existing approval rules.
- The narrow direct routes for confirmed standalone repairs and non-feature records, directed operations, release metadata and behavior-preserving maintenance remain with their existing workflow and source authority. Feature content and repairs needed to finish a feature follow its epic.

- No generator dispatch before an approved spec: strawman → grilling → to-spec → the user's optional spec-review decision → explicit approval.
- Spec review is never automatic and never runs in the author's context. A revision needs a new yes before another pass.
- The spec is the binding contract. Platform evaluators judge implementation against its acceptance criteria.
- Missing decisions go back to grilling. The approval renderer maps the spec one-to-one; it does not re-derive it. The local-HTML default renders directly; configured handlers own any hosted-review requirements.

## Pipeline skill protocol

State expected inputs and assumptions. Announce each phase as `[Step N — skill]`, including the ticket-count call after drafting. Stop at the user's direction choice, spec-review decision, spec approval and execution-mode choice.

Track phases with the running tool’s task tools when available. Mark further slicing skipped when the spec fits one implementation child; still complete parent/child publication and coverage verification.

**Data-model practice:** when a feature feeds a ranking or scoring algorithm, persist user intent as a first-class record rather than reconstructing it from structure.
