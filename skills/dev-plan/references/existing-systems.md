# Existing systems

**Can an existing system do 90% of this?** Apply this rule to every addition,
from the first proposed direction through the interview, spec and review.

For every spec that adds anything, require `## Existing systems`. For each
addition, inspect the repository and name every existing system it touches or
overlaps, the overlapping features, their source files, and whether it reuses them.
Examples include pages, forms, settings, stores, services, jobs, entry points.
The check covers every feature of an existing system and is not limited to the listed examples.

For each feature not reused, give a specific reason grounded in the cited file's
capability or responsibility. A generic claim that it is unsuitable is unsupported.
A proposed second entry form must be compared with the existing page's input
form and backing store; mentioning the page alone is insufficient. A proposed
keyboard shortcut must be compared with an existing command even without new
infrastructure. Inspect the files rather than assuming an overlap or capability gap.

Carry this evidence as the Existing-systems audit from strawman through grilling
into the spec. Resolve unsettled product choices during grilling, before drafting.
If an addition has no overlap, retain the section, name the addition and record
where and what was searched and the no-overlap result; do not invent systems.
Only a change that adds nothing (for example, deletion only) omits the section.

At self-check and review, a missing section, missed overlap or unsupported reason
requires revision. At review it is a Significant finding and requires `ITERATE`.
Reusing the existing feature or documenting a capability gap grounded in its source
file clears that finding. The rule is identical in Claude Code and Codex.
