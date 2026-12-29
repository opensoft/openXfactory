---
Status: ratified
Ratified: 2026-12-23 by Brett Heap at 911804c8a (review/ratification.md)
Authored: 2026-12-22
Kind: governance
code_surface: openxFactory
target_release: implemented (future neutral contracts and conformance tests on main after ratification)
---

# Let people choose who can use their computer through Omnigate rings

The [owner decision](review/ratification.md) covers the shared contracts and
assigns [feature 051](../../../specs/051-omnigate-ring-contracts/spec.md) to openXfactory.

## Why

A clinic that buys medXfactory wants staff computers to serve that clinic alone.
One employee also wants to donate spare time on a personal PC to the medXfactory
community. Someone with no employer affiliation might contribute to medXfactory,
adXfactory and codeXfactory from one computer. Each needs a clear answer to
**whose work can run here, and how much of my machine can it use?**

The [identity contract](../../../contracts/identity-brokering/README.md) allows
one person to belong to several organizations. The
[worker contract](../../../contracts/worker-enrollment/README.md) distinguishes
managed hosts and volunteer engineers. Neither records a contributor's choice of
work sources or a budget for each. The
[personal enrollment design](../../../ideation/brainstorm/omni-unattended-worker-enrollment-authorization.md)
leaves public eligibility open. This proposal opens signup to everyone and
requires an independent decision before a job can run.

## What Changes

- Offer one signed Windows download, provisionally **Omnigate Connect**. Anyone
  can create and verify an account without an Opensoft login, employer, purchase,
  invitation or Intune enrollment. Keep managed distribution through Intune.
- Define a **ring** as an identified source of permitted work, with a steward,
  admission policy, job sources and data limits. Provision a private ring for
  each purchased factory instance. Let customers invite staff. Publish separate
  community rings that people can discover and join individually.
- Let one person join several rings and choose a different subset on each device.
  Selecting only the clinic must never accept community jobs, even when idle.
  Joining a community never grants access to its customers' private jobs.
- Show the owner a total computer budget, hours and a maximum share for each
  selected ring before installation. Display actual limits, unused capacity and
  usage. Let the owner reduce, pause, resume or withdraw each share independently.
- Install qualified prerequisites automatically, resume after an owner-approved
  restart and prove each selected route with a harmless test. Enforce the
  approved source, data release, isolation and resource limits on every attempt.
  Recheck authority before accepting results.

## Capabilities

### New Capabilities

- `omnigate-participation` covers public signup, the signed app, device consent,
  installation, qualification and withdrawal.
- `omnigate-rings` defines private and community membership, independent device
  selection, dispatch restrictions and revocation.
- `omnigate-compute-sharing` defines aggregate resource limits, per-ring shares,
  scheduling, metering and owner controls.

### Modified Capabilities

- `workstation-intake` adds a separate personal contribution choice to
  **Enrollment handoff authority**. The managed choice retains Microsoft
  enrollment and tenant verification.

## Impact

openXfactory owns the neutral rules and conformance examples. The
[design](design.md) describes the API, failure cases, compatibility and separate
handoffs for identity, installer, broker, worker, scheduler, fleet and domain
owners. The [tasks](tasks.md) define review and evidence for one upstream
Spec Kit feature. Existing installations keep their current scope.

This decision authorizes no deployment, new membership, patient data sharing,
billing, credit exchange or change to any existing runner. Implementation,
contract publication and individual factory rollouts require their own evidence.
