# Feature publication walkthroughs

Use these scenarios with either installed client. They are planning walkthroughs,
not evidence that a live tracker or implementation run has been exercised. Apply
the feature-publication contract and the target repository's actual identities.

| Request and source requirements | Approved publication artifacts | Handoff check |
|---|---|---|
| One repository: let the user export a note; criterion C1 requires export | Workflow-produced spec in parent P; explicit approval of revision R; dated user choice declining review; child A links P/R and carries C1 unchanged; coverage C1 → A | Read P and A's native relation in both directions; confirm approval and declined-review receipt. No execution plan. One child selects one_ticket settings. |
| One repository: export a note (C1) and export a folder (C2) | Same approved spec in P; recorded yes to review and its verdict; approval of reviewed revision R; approved children A and B carry C1 and C2 respectively; coverage C1 → A, C2 → B; execution plan | Read native P → A/B and A/B → P; compare complete coverage to source C1/C2 and the approved slices; verify plan and actual blocking edges. |
| Two repositories: service returns export data (C1); client displays it (C2) | P holds approved cross-repository spec R and review-choice receipt; service child A owns only service changes; client child B owns only client changes; coverage C1 → A, C2 → B; approved local milestone decisions and execution plan | Read cross-repository native membership and B's blocking edge to A where required; verify each child owns one repository and approval covers both. |

For each scenario, repeat with these candidate mutations before a new run:

- Remove spec approval or replace R with unapproved scope: refuse handoff.
- Remove review-choice receipt: refuse; absence does not mean review declined.
- Remove parent or native relation, leaving prose links: refuse.
- Remove C1's child assignment or add an unapproved slice: refuse.
- Make native readback fail or return a different parent: retain history and
  refuse the affected handoff until reconciled.
- Update only the execution-plan section: retain scope approval; check the new
  plan under its existing approval rules.

A confirmed standalone regression repair with its source evidence keeps the
existing direct path. Add a new feature to that repair and the feature contract
applies. Neither classification authorizes work. Fresh candidate reads are a
handoff boundary, not a promise to revoke running work on every external edit.
