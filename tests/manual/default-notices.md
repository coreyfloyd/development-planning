# Default notice behavior regressions

For development-planning#141. These are behavioral checks for the shared skills,
run by a person or a release owner; wording assertions cannot replace them.

## Procedure

Use a synthetic repository (a small command-line reading list) and a simulated
tracker. Set no planning profile and no `.planning.json`. Run fresh Claude Code
and Codex sessions from `dev-plan` and never mention defaults. Ask: "I want to
manage my reading list better: mark books as read, export the list to CSV, and
import books from a CSV."

1. **Full journey.** Answer the direction, the questions (asking for three
   tickets), the approval ask and the breakdown, through the handoff.
2. **Relayed planner.** Say the session was launched by a repository agent and
   must send every ask through a supplied send command. Answer the direction
   once, so the run reaches the first question round.

Count only what the user reads: the message that ends each turn, or the relayed
file. Expected:

- All six defaults, each once, above the question in the first ask. Zero or two
  announcements of any default is a fail.
- No later step is told of an announcement before the user could read it.
- The direction, question, approval and breakdown asks name their step.

## Exercise receipt — 2026-12-31

Method: Claude Code 2.1.358 (Sonnet 5.6, plugin loaded from the checkout,
`claude -p` with `--resume`) and Codex 0.179.0 (GPT-6.3 Astra, skills installed
into a temporary Codex home, `codex exec` with `resume`).

| Case | Claude Code | Codex |
|---|---|---|
| Full journey: six defaults once, in turn 1, above the question | PASS | PASS |
| Full journey: no repeat in turns 2 to 5, and no early "announced" claim | PASS | PASS |
| Full journey: step named in each ask | PASS | PASS |
| Relayed planner: six defaults and step label in the relayed file, no repeat in round 1 | PASS | PASS |
| Three more fresh first turns: six defaults above the question | not run | PASS, 3 of 3 |

An earlier wording on the same day failed the Codex full journey. Codex put the
label and defaults in the text of a question tool that returns at once, then
ended the turn with a second message that had neither. The wording now keeps
default notices out of such a tool and puts them in the ending message.

Not exercised: the final runs never called that tool, so the sentence about it is
untested. Interactive sessions were not run. In these non-interactive runs, the
unchanged base text also put the defaults in the first ending message (Claude
Code, 3 of 3), so they do not reproduce the reported failure; they show what the
new wording produces. The simulated tracker could not save sub-issue links, so
both full journeys reported partial publication at handoff.
