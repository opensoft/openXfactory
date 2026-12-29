# Managed QA browser receipts

## Why

An enrolled browser worker can reuse a QA-owned identity session. Clearing needs to distinguish this mode from an operator signing in within each test and require independent control-company evidence for the new mode.

## What Changes

- Add a managed sign-in mode and a bounded zero-match control to the browser acceptance receipt.
- Keep validation compatible with already issued manual receipts.

## Capabilities

### New Capabilities

### Modified Capabilities

- `clearing-dispatch-boundary`: Declares the acceptance evidence required under managed sign-in.

## Impact

Updates the canonical QA browser receipt schema, documentation and conformance tests. Consumers separately authorize their identities and workloads.
