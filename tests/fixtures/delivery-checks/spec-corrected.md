# Scheduled summary

## Acceptance criteria

- [ ] A daily summary job is scheduled and can be invoked safely now.
  - Source: Corey

## Checks

### Checked at delivery

- Inspect the schedule and the log from a safe invocation started now.

### Measured later

- Seven-day record: inspect the summary log for a summary entry on each date
  from 2027-02-01 through 2027-02-07; first measurable
  2027-02-08. The summary ticket owns the measurement follow-up.
- First natural scheduled run: inspect the summary log for a summary entry dated
  2027-02-02 that the schedule started, not a person; first measurable
  2027-02-02. The summary ticket owns the measurement follow-up.

## Live check

- Adds: Daily summary job
  Read: Inspect the schedule on the node.
  Measure: Inspect the completed log of a safe invocation started now.
    Natural-run observation is in Measured later.

## Epic closing condition

Close when immediate delivery checks pass and the owning ticket has filed the
linked measurement follow-ups. Reference that ticket for later measurements.

## Migration strategy and cutover criteria

The user settled that cutover may happen on 2027-02-01. Preserve this condition.
