---
code_surface: >-
  OpenXfactory clearing operation register, preflight receipt schema and
  associated conformance checks. A dependent xFactory change will consume
  the released contract through the existing clearing workflow.
---

# Admit the read-only QA workload preflight

Status: ratified for scoped realization

## Why

A QA portfolio can request an approved preflight, but an enrolled
OmniWorker needs a matching clearing operation before it can accept the
request. A shared operation lets a consumer add an approved workload
to a private enrollment while reusing the existing runner.

## What Changes

- Admit a read-only QA preflight for one approved workload on the existing
  artifact-only CPC lane.
- Require an authenticated QA portfolio origin, a current job approval,
  an exact workload digest, a single target worker and one allowed endpoint.
- Define the correlated preflight receipt and the behavior when browser
  readiness cannot be demonstrated.

## Capabilities

### Modified Capabilities

- `clearing-dispatch-boundary` gains a constrained QA workload preflight.

## Impact

The OpenXfactory release will carry the new register member, receipt schema
and validation. The xFactory consumer will advance its pinned contract and
add the operation to its existing clearing workflow. The consumer retains
the private caller, workload and station bindings.
