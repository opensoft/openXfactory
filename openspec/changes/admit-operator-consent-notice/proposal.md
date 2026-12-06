## Why

A governed workload can finish routine checks and stop because a human must
perform browser consent. The closed clearing register has no notice-only
operation for that handoff; an existing execution or acceptance operation
must not be reused as permission to send a notice or resume work.

## What Changes

- Propose a neutral `operator-consent-notice` operation that recognizes an
  authenticated, fresh, job-bound pause and can deliver one private notice
  to the independently bound operator after explicit activation.
- Separate the notification outcome from human consent, runner dispatch,
  browser acceptance, and release evidence. The workflow remains paused.
- Keep this change proposal-only. Do not change the live register, workflow
  choices, hosts, notification transport, rollout settings, or product gates.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `clearing-dispatch-boundary`: Propose an additive hosted-only operation
  without broadening any existing member.

## Impact

This draft defines a neutral operation and its review requirements. A later,
separately reviewed realization will need a compatible canonical register
and validator, an aligned consumer pin, and independently approved private
recipient policy. Neither realization nor activation is authorized here.
