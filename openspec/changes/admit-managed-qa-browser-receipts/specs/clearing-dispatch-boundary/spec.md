# Clearing dispatch boundary

## ADDED Requirements

### Requirement: Report managed browser acceptance

When the approved browser workload uses managed sign-in, its acceptance receipt SHALL report that mode and independent zero-match evidence for the configured control company.

#### Scenario: Managed sign-in has a passing control
- **WHEN** the finalizer verifies the managed browser observation and the independent control reader reports zero matches
- **THEN** the receipt records the managed sign-in mode and the control result

#### Scenario: Managed receipt lacks a passing control
- **WHEN** the managed browser receipt omits the control or reports a nonzero count
- **THEN** clearing refuses that receipt
