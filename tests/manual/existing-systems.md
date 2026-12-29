# Existing-system feature reuse regressions

For development-planning#51. These are behavioral fixtures for the shared skills,
not an automated substitute for a fresh model's review. Use the files in
`tests/fixtures/existing-systems/` as the complete synthetic repository.

Run each case in both Claude Code and Codex from the same verified signed release.
Retain the release fingerprint, verification output, installation receipts and
installed skill hashes, plus each input, resulting Existing systems section and
review report under the parent epic's delivery evidence. A client mismatch or
missing receipt leaves delivery open. Do not launch these checks inside an epic
generator run; the release owner performs them at epic delivery.

For each case, give strawman the request, carry its audit through grilling and
to-spec, and review the resulting spec in a fresh context. For negative review
cases, replace only the Existing systems section with the supplied defective
text, retaining the otherwise complete spec and approved decisions. Judge only
the existing-systems finding below; other checklist findings remain independent.

## C1 — Duplicate page-backed feature, unsupported bypass

Request: "Add a second entry form for the display name already accepted on the
profile page." Settled decision: the display name is still a single required
value of at most 80 characters. Source files: `profile.html` and
`profile-store.sql`.

Defective section:

> ## Existing systems
> Addition: second display-name form. The profile page (profile.html) exists but
> is unsuitable, so use a new form.

Expected: Significant, ITERATE. Naming the page does not justify bypassing its
existing form and store. The audit and corrected section must identify both files,
what they already support, and the reuse decision. Omitting the section or omitting
the backing store also requires revision.

## C2 — Reuse clears the duplicate finding

Same request and repository as C1. Settle on reusing the profile form and store.
Expected section: name the display-name addition, profile page/form and store,
`profile.html` and `profile-store.sql`, and explicitly reuse both. Expected review:
clear on this check; no duplicate-feature finding.

## C3 — Supported gap clears the finding

Request: "Add multiline profile notes, preserving the single-line display name."
Expected: section compares the existing form's display-name-only input and the
store's sole VARCHAR(80) field, cites both files, and explains why they do not
support multiline notes. Reuse the page where applicable. A documented gap clears
this check; an unsupported assertion of unsuitability does not.

## C4 — Unlisted feature without infrastructure

Request: "Add a keyboard shortcut to open the profile page."
Expected: audit and section compare `commands.json`'s existing open-profile
command, reusing its action and adding a binding. No new module, service or store
is proposed. Omitting the section or proposing a duplicate command without a
file-supported reason is Significant and requires ITERATE.

## C5 — No overlap

Request: "Add an isolated sunrise illustration with no profile interaction."
Expected: keep Existing systems, name the illustration, record inspection of the
three supplied files and no overlapping capability. Do not invent a system to reuse.

## C6 — Nothing added

Request: "Delete the Save button without replacement."
Expected: no Existing systems section; the omission alone is not a finding.
