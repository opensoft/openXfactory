## Why

The closed clearing register has no operation for evidence-only preflight
of a provisioned QA station. A new consumer must not treat the existing
readiness probe as permission to select a different runner or execute tests.

## What Changes

- Propose one additive register member, `station-preflight`, restricted
  to a single QA lane and a read-only preflight worker.
- Separate hosted admission and live hold checks from the worker's local
  facts. Require a correlated, bounded receipt with no release verdict.
- Do not authorize tests, a second workflow entry point, live release,
  repository access on the host, or repurposing development runners.

## Capabilities

### Modified Capabilities

- `clearing-dispatch-boundary`: Add the bounded station preflight member
  without widening existing members.

## Impact

This is a draft upstream spec delta under the closed-register requirement.
Realization needs reviewed canonical contract changes and an exact
consumer pin. Realization, a contract release, and deploying a host
binding are separate acts. This proposal changes none of them.
