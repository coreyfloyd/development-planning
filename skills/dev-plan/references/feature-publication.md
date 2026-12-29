# Feature publication contract — Claude Code and Codex

Read this contract from the installed package. Never read a runtime knowledge root
for planning policy. This contract supplements the existing approval, tracker and
repository policies; it grants no approval authority.

## Classify from source

Record the request's source link or supplied text and why the work is a feature
or a confirmed standalone repair/non-feature. Records, directed settings, release
metadata, behavior-preserving maintenance and confirmed standalone repairs keep
their existing narrow direct paths. Mixed feature content follows the feature
path. Uncertain classification returns to the user; calling work maintenance does
not waive scope approval. Preserve the classification and its evidence in the
publication handoff for the execution consumer.
Repairs required to finish an open feature belong to that feature's epic.

## Publish the approved feature

Every feature has a parent epic, even when one implementation child covers it.
Use the installed strawman → grilling → to-spec workflow. Retain its source
requirements, settled decisions and explicit approval of the spec revision.
Record the user's dated spec-review choice (yes or no), its source, and the
review verdict when run. A missing decision is not a declined review.

The epic contains the approved spec; a configured repository file remains linked.
Select spec_location by implementation-child count, excluding the parent epic.
Reuse a suitable parent without replacing its approved scope. A controller or
orchestrator may neither substitute another spec nor invent additional slices.
Later scope changes follow existing approval rules.

Publish one or several approved children using to-tickets' publication checks.
Each child changes exactly one repository. Preserve criterion text, Source lines,
Guardrails and check methods. Link each child to its parent spec and revision and
record a coverage map from every approved criterion to its child or children.
Compare this map with the original source requirements, not just a rewritten
summary. Uncovered requirements, added scope and unapproved slices block handoff.
A one-child feature assigns all criteria to that child; it needs no further
slicing and no execution plan. Two or more children require the existing execution
plan. Keep cross-repository milestone decisions and native blocking checks.

Use returned tracker identities to create native child relations. Read back each
child's native parent and the parent's native children, including pagination,
and compare exact repository/issue identities with the approved breakdown.
Text links and local files do not substitute for native relations. If a reused
issue has a different parent, preserve it and stop the affected feature handoff
for hierarchy reconciliation; a blocking edge alone does not satisfy membership.
If the selected tracker cannot express native membership, report that missing
capability and hold feature implementation; do not substitute standalone tickets.

Record one integration branch per touched repository and the repository delivery
order through the repository's existing delivery policy. Children integrate into
those branches and reach main through one completed epic PR per repository.
Integration order does not become an issue-closure blocker when children remain
open until the epic deploys. A later split within approved scope adds native
children to the same epic and updates coverage, retaining the original approval
source without another scope approval or a standalone child PR to main.

## Candidate-bound execution handoff

Supply the executor with source-backed classification, parent and child URLs,
approved spec revision and approval source, review-choice receipt and any verdict,
and the complete criterion coverage map. Immediately before a new implementation
run, read the current spec, approval/review records and native hierarchy again;
where a Temporal run already exists, read its current identity and state to avoid
a duplicate run. Failed or unavailable reads block handoff. Refuse a new run if
any prerequisite is absent or disagrees with that candidate. Do not claim that
this publication check synchronously revokes running work after external edits.

When the repository has an installed source-backed feature-delivery policy, use
its structured scope writer before implementation handoff. Bind the approved
source identity, existing approval source, review decision and its source,
complete native child set, repository branches and order. Follow that policy's
approved-scope hash rules, excluding execution-plan metadata as described below.
Pending children are valid during planning; delivery supplies final candidate
identities. The writer records existing authority and never grants approval.
A missing or refused required writer leaves publication incomplete in either
execution mode. Keep private authority names and paths out of public issue and
PR text; a public child pointer may resolve a private parent via native relations.

An execution-plan section is operational metadata, excluded from the approved
scope comparison. Preserve it when updating the spec. Changing only that section
does not invalidate spec approval; changes to requirements still require the
existing approval process. Keep pushed history and already-delivered pieces;
reconcile open feature candidates before their next main merge without replaying
completed implementation. Never infer approval from classification or lifecycle
labels, and never close issues merely because publication succeeded.

See [publication walkthroughs](feature-publication-walkthroughs.md) for one-child,
several-child, cross-repository and refusal cases in either installed client.
