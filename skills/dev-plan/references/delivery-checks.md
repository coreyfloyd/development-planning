# Delivery checks

A check that can pass only after time passes, on a later date or after a future
scheduled run is not a delivery check. Put it under `Measured later` with what
to measure, how to measure it and its first-measurable calendar date (`YYYY-MM-DD`).
Preserve settled dates and observation windows; never invent a date or drop an
item. Missing material choices return to `grilling`.

Apply this rule to `Checked at delivery`, `## Live check`, ticket and epic closing
text, and after-deploy conditions for closing. Later measurements never keep a
ticket or epic open. At close, the owning ticket files one linked measurement
follow-up per item through the tracker's closing workflow; other slices and the
epic reference that owner rather than filing duplicates.

A condition the user settled for when a cutover may happen stays in the migration
section. This rule governs closing a ticket or epic, not permission to cut over.
