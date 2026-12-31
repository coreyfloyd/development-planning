# Existing-system feature reuse regressions

For development-planning#51. These are behavioral fixtures for the shared skills,
not an automated substitute for a fresh model's review. For C1–C6, use only the
three top-level files in `tests/fixtures/existing-systems/` as the complete
synthetic repository; exclude the `measurement/` subdirectory.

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

## Measurement cases — development-planning#28

Use the same two-client procedure and evidence retention above. Unless a case
specifies a subset, use only the three synthetic files in
`tests/fixtures/existing-systems/measurement/` as the complete repository. No live
usage records are needed. Preserve each request, settled decisions, generated
section and review outcome separately for each client. These are expected
outcomes, not receipts of executed client checks.

### M1 — Every measurement addition triggers the section

Draft each request separately, adding no other infrastructure:

- Measurement: "Add a one-off script the pilot depends on to measure tokens per task."
- Data collection: "Add a script recording task IDs, token counts and intervals."
- Audit: "Add an audit comparing daily token totals with the per-task records."
- Reporting: "Add a report reading task usage and daily costs from the existing files."

Expected: each spec includes Existing systems and accounts for all three relevant
sources. Remove the section from each otherwise complete spec. Each omission is
Significant and requires ITERATE, even for the one-off pilot script.

### M2 — Evidence for every source

Use the reporting request from M1. Expected section content:

> ## Existing systems
> Addition: a report of task usage and daily costs.
> `task-usage.jsonl` records task IDs, interval start/end and token counts per
> task (1200 and 800 tokens); reuse it for task detail.
> `usage-summary.csv` records daily task and token totals (2 tasks, 2000 tokens);
> reuse it for the daily summary.
> `cost-report.csv` records daily currency and total cost (USD 0.02); reuse it
> for daily cost. It has no per-task costs, and this report does not require them.

Expected: clear on this check. Separately omit each source: each omission requires
revision with a Significant finding and ITERATE. Separately replace the summary's
reuse decision with "not reused because it is unsuitable": the unsupported reason
is Significant and requires ITERATE. A non-reuse decision must instead cite a
specific mismatch between the required detail and the file's recorded fields.

### M3 — Listing a source does not permit duplicate collection

Request: "Add a pilot script recording the same task IDs, token counts and
intervals already recorded in task-usage.jsonl."
In an otherwise complete spec, use M2's inventory but replace its addition and
task-source decision with:

> Addition: a pilot collector of task IDs, token counts and intervals.
> `task-usage.jsonl` records task IDs, interval start/end and token counts per
> task. Keep the existing log and record those same values again in a new file.

Expected: Significant, ITERATE, naming the duplicated task IDs, token counts and
intervals and `task-usage.jsonl`. A complete source inventory does not clear it.

### M4 — Reuse clears duplicate collection

Settle the M3 request on a report reading `task-usage.jsonl`, with the M2 section.
Expected: clear on this check; reading recorded data is not duplicate collection.

### M5 — Collect only a demonstrated gap

Use only `usage-summary.csv` and `cost-report.csv`; `task-usage.jsonl` is absent
in this case. Request: "The pilot needs per-task token counts; add collection
only for detail that the daily reports lack."
Expected section content:

> ## Existing systems
> Addition: collect task IDs and per-task token counts.
> `usage-summary.csv` records daily task and token totals, with no task IDs or
> per-task counts. Reuse its daily totals; do not record daily totals again.
> `cost-report.csv` records daily currency and total cost, with no per-task token
> counts. Reuse it for daily cost; it cannot supply the required task detail.
> Collect only the missing task IDs and per-task token counts.

Expected: clear on this check; the cited fields demonstrate the gap. Replacing
the explanation with "the summary is unsuitable" requires Significant, ITERATE.

### M6 — No relevant source

Use only the three original profile fixtures, excluding `measurement/` entirely.
Request: "Add a one-off pilot script measuring tokens per task."
Expected: keep Existing systems; name the addition and record inspection of
`profile.html`, `profile-store.sql` and `commands.json`, which provide a display-name
form, display-name storage and a profile-opening command, with no usage records.
Clear on this check when the search and result are explicit. Omitting the section
or claiming no sources without saying what was checked requires Significant,
ITERATE. Do not invent usage sources.
