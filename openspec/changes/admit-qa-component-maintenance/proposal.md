---
Status: ratified for scoped realization
Authored: 2026-12-14
Kind: governance
code_surface: openxFactory (governed clearing contract and conformance fixtures)
target_release: implemented (activation requires a released contract and independent authorization)
---

Ratified on 2026-12-15 for the [Omni001 pilot](review/ratification-2026-12-15.md).

## Why

An enrolled QA worker needs a way to replace an approved browser component without granting browser tests permission to update their host. The current closed register has no such operation. The one-time endpoint installation and the later servicing of a component need separate evidence.

## What Changes

- Propose a distinct `qa-component-maintenance` operation for a single enrolled QA worker. Keep the current register and existing operations unchanged pending ratification.
- Bind one approved intent to one target, one immutable release, an exclusive reservation and independent post-installation evidence.
- Keep browser jobs held across failures and require a fresh reconciliation decision before resuming them.

## Capabilities

### New Capabilities

### Modified Capabilities

- `clearing-dispatch-boundary` specifies the maintenance admission, exclusion and receipt requirements for enrolled QA workers.

## Impact

The implementation will require an independently reviewed registry change, schema and conformance fixtures, a released provider bundle, matching consumer pins and protected scheduler support. This proposal cannot authorize an installation, new runner, secret, entitlement, dispatch, workflow revision or browser test.
