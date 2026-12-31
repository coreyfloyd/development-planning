# User interaction — Claude Code and Codex

Read this contract before any planning step that needs a user decision, including
standalone entrypoints. It governs delivery and waiting, not the choice of a
messaging service or harness mechanism.

## Route and wait

When planning is agent-launched, carry every question through the launching
repository agent's user channel. The launch brief must identify that agent and
how to send questions and receive the user's answers. Its deliverable is grilling
rounds followed by a spec after settlement, never a spec with unanswered interview
questions. The launching agent relays the questions and returns the user's
answers; it does not answer product decisions on the user's behalf.

In a user-started session, ask in the active conversation. Use the running tool's
question tool when available and appropriate; otherwise use prose. A question
tool is not itself evidence of delivery to an absent user: follow the launch
route. If a tool cannot fit a round, preserve its question codes across messages.

Send each grilling round as a self-contained ask: stable codes (Q1, Q2, ...),
context, alternatives and tradeoffs, and a recommendation for each independent
question. Make clear how the user can accept the recommendations or answer by
code. Do not reuse a code for a different question in the same interview.

Wait for the user's answers before continuing dependent planning. Elapsed time,
a delivery acknowledgement, silence, an agent's recommendation, or a partial
reply is not an answer to an unresolved question. Keep unanswered codes open;
clarify ambiguous replies and ask only the remaining questions. Recompute the
frontier from actual answers. An investigation or direction pick does not substitute
for delivering grilling questions and receiving the user's answers.

If the route is missing, unavailable, or fails, report the delivery block to the
launching agent and retain the pending round. Do not fall back to an unattended
terminal, invent answers, or advance to a spec. Independent fact gathering may
continue while a required answer is pending.

The ask text is what the user reads to answer: the message that ends your turn and
waits for them. Another delivery takes its place only when they answer from it: a
question tool that holds your turn until they answer, a round sent to the
launching agent, or a hosted or picture ask to a user who is not reading this
conversation. A question tool that returns at once does not: leave default notices
out of its text and put them in the ending message. Text written between tool
calls does not count: the tool may shorten or hide it. In a `dev-plan` run, each
ask text names its step as `[Step N — skill]` and carries any pending default
notices above its questions
([planning settings contract](planning-settings.md#resolve-before-acting)). A
launching agent relays the label and notices unchanged with the questions.

## Interview handoff and drafting gate

Keep a compact interview record in the conversation or the existing planning
handoff, not a new required document. For each round retain its question codes
and text, delivery reference (conversation message or relay receipt), the user's
answers and answer source (message or returned user reply), and unresolved codes.
Also retain every pause, pace, retry or review-round limit, or override the user
states for running the work, asked or not, with its date and their words.
Relay receipt alone proves delivery, not settlement. Carry this record across
agent handoffs; a new planner must resume unanswered questions rather than assume
an earlier agent settled them.

The user's last answer that empties the frontier is their confirmation of shared
understanding. Pass it and its answer source with the interview record to `to-spec`
and start drafting. Never send a separate ask to confirm the scope, a summary or
"drafting only". Before any spec is written, `to-spec` checks that questions were
delivered and answers settled the frontier. Missing evidence or an unresolved
decision returns to `grilling` before drafting. Do not manufacture a question when
approved criteria already determine its answer; the recorded basis is the evidence
for that decision, also when it leaves nothing to ask.

## One approval ask

After grilling, the next message that needs an answer is one spec approval ask. It
carries everything the user must decide before work starts (`to-spec` §Spec approval
ask); nothing is asked ahead of it or held back until after it.

- **Approve:** a yes approves the scope and the spec together, with the items the
  ask lists as also accepted. It does not answer an open question or choose the
  review. Once the ask is delivered, a plain go ("move forward",
  "do it") is that yes. A go sent before the user was shown the spec is not.
- **Approve with review:** the review runs first. The approval stands, and is
  recorded in the tracker, once its findings are applied, unless they change scope,
  behavior or a criterion shown in the ask; then ask once more, showing only what
  changed.
- **Review only:** run the review, then send the ask again. This is not approval.
- **An open question left unanswered:** ask only that question. Its answer completes
  the approval, unless it changes scope or criteria.

On approval, record it, start the next step in the same turn, and reply with what is
starting now and when it lands. Never answer a yes with "approval is still pending".

## Other user checkpoints

Apply the same route and wait rule to every required user checkpoint:

- The strawman direction choice and any optional screen design offer.
- Each grilling round.
- An offered change to ticket count or destination; spec approval (§One approval
  ask); any questions raised by review or revision.
- Breakdown approval for several tickets, which carries any milestone or epic
  decision the spec approval did not settle and the recommended execution mode.

An informational offer such as the ticket-count override does not create a new
mandatory approval; preserve the originating skill's rule. When the user requests
an override, settle it before dependent publication. Never infer spec-review
consent, spec approval, or breakdown approval from delivery or a direction pick.
If review introduces a new material design question, return it through grilling
and settle it before revising the spec or requesting approval.
