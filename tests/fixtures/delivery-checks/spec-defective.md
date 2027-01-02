# Scheduled summary

## Acceptance criteria

- [ ] A daily summary job is scheduled and can be invoked safely now.
  - Source: Corey

## Checks

### Checked at delivery

- Seven-day record: inspect the summary log for seven consecutive daily entries.
  The settled observation window is 2027-02-01 through 2027-02-07; first measurable
  date is 2027-02-08. Required before closing.

### Measured later

None

## Live check

- Adds: Daily summary job
  Read: Inspect the schedule on the node.
  Measure: Wait for the first natural scheduled run on 2027-02-02 and inspect its log.

## Epic closing condition

Keep the epic open until 2027-02-08 to inspect the seven-day record.

## Migration strategy and cutover criteria

The user settled that cutover may happen on 2027-02-01. Preserve this condition.
