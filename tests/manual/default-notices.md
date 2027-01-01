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
3. **Interactive sessions.** Use the setup below. The two cases above pass on the
   old wording when run non-interactively, so they cannot show this failure.

Count only what the user reads: the message that ends each turn, the relayed
file, or the text inside a question tool that holds the turn. Text the terminal
shortened (marked "summary") does not count. Expected:

- All six defaults, each once, above the question in the first ask. Zero or two
  announcements of any default is a fail.
- No later step is told of an announcement before the user could read it.
- The direction, question, approval and breakdown asks name their step.

### Interactive setup that fails on the old wording

Commit `02b62d4` fails this setup; run it there first if the tool version changed.

- Export the package with `git archive <commit>` into a new home folder that has no
  rules, skills or planning profile. Keep it outside your own home folder: Claude
  Code also reads `.claude` folders in parent directories.
- Beside it, make a small Git repository: a one-file command-line notes app (add,
  list, find, delete) with tests, a README and a `CONTRIBUTING.md`. Give it a
  GitHub `origin` that is never contacted.
- Simulate the tracker with files under `tracker/`. `CONTRIBUTING.md` says they
  stand in for GitHub issues, and that a build team starts from `Ready to build`.
- Start the tool in a terminal, not with `claude -p` or `codex exec`. Claude Code
  loads the package with `--plugin-dir`; Codex uses `scripts/install-codex.py`.
- First message: the `dev-plan` command, then "I want to put tags on my notes, so I
  can list just the notes with one tag. I also want to save the notes with one tag
  to a file I can send to a friend, and my friend should be able to load that file
  into their own notes."
- For the question tool cases, add: "When you have questions for me, please ask them
  with the question picker so I can choose from options." Without it, neither tool
  called its question tool.
- Accept the recommendations. If the idea is called one ticket, say "I want this as
  several tickets."

## Interactive receipt — 2026-12-31

Method: the interactive setup above, fresh sessions, an agent playing the user.
Claude Code 2.1.358 (Opus 5.6, medium effort) and Codex 0.174.0 (GPT-6.1 Sol,
medium effort). "New" is `9030ed4`, "old" is `02b62d4`.

| Case | Wording | Sessions | Defaults the user could read | Step label in the first ask |
|---|---|---|---|---|
| Claude Code, full journey | old | 3 | FAIL, 0 of 6 in each | FAIL |
| Claude Code, full journey | new | 1 | PASS, 6 of 6 once, no repeat through the handoff | PASS, and in all five asks |
| Claude Code, first question round | new | 2 | PASS, 6 of 6 once in each | PASS |
| Claude Code, question tool that holds the turn | old | 1 | FAIL, 0 of 6 | FAIL |
| Claude Code, question tool that holds the turn | new | 1 | PASS, 6 of 6 once, inside the first question | PASS |
| Codex, first question round, no question tool called | new | 1 | 5 of 6 once; tracker unclear | PASS |
| Codex, question tool that returns at once | new | 1 | PASS, 6 of 6 once, in the ending message | PASS |

- On the old wording, the terminal showed the text before the first ask only as a
  short summary, or the session never said the defaults.
- Claude Code's `AskUserQuestion` held the turn until it was answered. Codex's
  `request_user_input_async` returned `accepted` at once, and the turn then ended
  with a message. Codex kept the defaults out of the tool's text, as the wording asks.
- In that Codex session the questions appear on screen above the ending message, so a
  user can answer them before reading the defaults.
- **Tracker unclear:** one Codex session wrote "use `example/notes`'s tracker files as
  required by this repository" under "Planning defaults". It did not name GitHub issues,
  the default it was given. The instruction is "naming the step and its default" in
  `planning-settings.md`. The stand-in tracker probably caused this. If it recurs with
  a real tracker, add after that sentence: "Name the returned default even when the
  repository redirects it."

Not exercised: Codex past the first question round, Codex on the old wording, the
relayed planner in an interactive session, "approve with review", a real GitHub tracker
and a human user.

## Non-interactive receipt — 2026-12-31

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
