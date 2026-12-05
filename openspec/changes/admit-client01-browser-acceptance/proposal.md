---
code_surface: openxFactory (clearing operation register, acceptance receipt schema and conformance tests). The xFactory consumer owns its private enrollment and the Portfolio, harness and CPC bindings.
---

# Admit the Client 01 CPC browser acceptance test

Status: ratified for scoped realization

## Why

The QA Portfolio can dispatch a CPC readiness preflight. LedgerLinc QA needs
an approved browser test that proves a staged invoice becomes one unposted
Business Central draft and that its linked PDF matches the staged original.

## What Changes

- Add a distinct browser acceptance operation to the closed clearing register.
- Admit a single use of the fixed LedgerLinc Client 01 workload through the
  QA Portfolio and the enrolled CPC OmniWorker.
- Pause for manual sign-in and publish a verified draft and PDF hash receipt.

## Capabilities

### Modified Capabilities

- `clearing-dispatch-boundary` gains a fixture-bound QA browser operation
  with constrained application writes and a correlated acceptance receipt.

## Impact

OpenXfactory publishes the registry and receipt contract. xFactory consumes
the released pin through its existing clearing workflow. The QA Portfolio,
isolated LedgerLinc harness and enrolled device supply the private bindings.
