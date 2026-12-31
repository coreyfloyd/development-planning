---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Read [the shared user interaction contract](../dev-plan/references/user-interaction.md) before asking for decisions
or continuing from another agent’s planning handoff. It applies in Claude Code
and Codex, including when the user is away from the terminal.

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Deliver the round through the interaction contract’s route, retain its delivery and answer evidence, then wait for the user's answers before the next round.

Ask the user about user-visible outcomes, authority, and failure behavior. Resolve internal mechanics from those decisions. Before asking a question, test whether an implementation agent could choose the answer from approved acceptance criteria; if so, do not ask it. Summarize proposed mechanics by identifying existing coverage, genuinely new behavior, and stall risk. Batched questions must cover independent decisions rather than facets of one mechanism.

Word every question so **"yes" accepts the recommended answer**. Put the recommendation in the question itself (for example, "Should we keep drafts until you publish?"), then explain the alternatives and their tradeoffs. Separate questions in a round with a horizontal rule (`---`).

Each question should be formatted like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer and why it beats the alternatives>

---
```

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

## Simplicity

For each added part (including a state, setting or option), ask: "what breaks if we
drop this?" Name the approved requirement that would fail; if none fails, propose dropping
the part. Do not invent a requirement to keep it.
Settle a decision whose answer is a value configuration already owns, or one the user
said should be configurable (which node, hours, counts, limits, schedules,
destinations, hosts, provider or model), as "follows setting X"; record the current
value as context only. A new setting is an added part: create it only when an approved
requirement needs the value to vary; otherwise record the value as fixed behavior.
Apply the normal frontier rules: resolve answers from approved criteria yourself
and bring only unsettled product decisions to the user. Carry the requirement
traces and at least one simpler alternative, with why it falls short, to `to-spec`.

## Migration and cutover decisions

Before handing off to `to-spec`, settle the migration strategy and cutover criteria
through the normal decision frontier. Establish which backups/recovery provisions,
measurements/baselines, verification, parallel or shadow testing, rollout sequence,
and cutover/rollback conditions apply. Record explicit **not applicable** decisions
where appropriate; these are choices, not a required set of mechanisms. Explain
material costs and delays before the user chooses.

Separate conditions that must pass **before cutover** from checks performed **after
deployment**. Missing historical measurements do not authorize a new baseline
collection stage, staging project, waiting period, or parallel system. Resolve any
material choice here; carry the settled decisions into the dedicated spec section.

Reason: an unrequested baseline-collection stage delayed implementation
(2026-11-12, development-planning#5).

## Existing-systems audit

**Can an existing system do 90% of this?** Apply [the shared existing-systems rule](../dev-plan/references/existing-systems.md) to every addition.
Before the first round for a direction that adds anything, produce an **Existing-systems audit**. When `dev-plan`
supplies its strawman audit, verify it remains applicable; when grilling runs
standalone or it is missing, inspect the repository context and produce it here.
Record the addition, overlapping features and file evidence, reuse choices and supported reasons for non-reuse as required by the shared rule. Resolve a
product choice through the normal frontier before drafting; do not defer the
audit to `to-spec`.

Carry the completed audit unchanged in the final handoff with the settled
direction, rejected directions, and resolved decisions. If the direction adds
nothing, record that no existing-systems audit is required. With an addition but no overlap, carry the search result instead.


When called by `dev-plan`, build the first round on the settled direction from `strawman`. Standalone grilling does not invoke `strawman`.

## Handoff to to-spec

Mark every settled decision in the handoff with its source, so `to-spec` can tag
each acceptance criterion:

- **User's words:** the user stated it. Give the date and their words.
- **Accepted recommendation:** a planner recommendation the user answered yes to.
  This counts as the user's words: give the date, the recommendation and their
  answer.
- **Planner detail:** the planner filled it in without the user stating or
  accepting it.

Never mark a decision as the user's without their dated words.

Also carry every run direction the user states at any point in planning, asked or
not: a pause, pace, retry or review-round limit, or override, with its date and
their words (`to-spec` §Run directions).

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Hand off to `to-spec` with no separate confirmation (interaction contract §Interview handoff and drafting gate). Standalone, end with the settled decisions; start no implementation from them.
