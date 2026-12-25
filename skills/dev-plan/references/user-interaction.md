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

When the frontier is empty, send the settled decisions through the same route
and wait for the user's explicit confirmation of shared understanding. Pass that
confirmation and its answer source with the interview record to `to-spec`.
Before any spec is written, `to-spec` checks that questions were delivered,
answers settled the frontier, and the user confirmed shared understanding.
Missing evidence or an unresolved decision returns to `grilling` before drafting.
Do not manufacture a question when approved criteria already determine its answer;
record that basis and still obtain the user's final confirmation.

## Other user checkpoints

Apply the same route and wait rule to every required user checkpoint:

- The strawman direction choice and any optional screen design offer.
- Each grilling round and final shared-understanding confirmation.
- Confirmation of test seams; an offered change to ticket count or destination;
  the optional spec-review decision; spec approval and any questions raised by
  review or revision.
- Breakdown approval, milestone or epic creation approval, and the choice of a
  cross-repository milestone.
- The execution mode choice and any remaining execution-handoff decisions.

An informational offer such as the ticket-count override does not create a new
mandatory approval; preserve the originating skill's rule. When the user requests
an override, settle it before dependent publication. Never infer spec-review
consent, spec approval, or breakdown approval from delivery or a direction pick.
If review introduces a new material design question, return it through grilling
and settle it before revising the spec or requesting approval.
