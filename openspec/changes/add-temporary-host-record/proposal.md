---
Status: draft
Authored: 2026-12-27
Kind: governance
code_surface: none (this change edits requirement text only; omniGate, omniManager and the Enrollment Broker build the behavior under their own changes)
target_release: implemented (no contract bundle is cut)
sequenced_after: [add-worker-enrollment-broker, add-omnigate-rings, define-foundry-orchestration, give-omnigate-its-own-triad]
---

# Let a first test host work without a lease for a short time

## Why

The ratified
[lease rule](../add-worker-enrollment-broker/specs/worker-enrollment-broker/spec.md)
stops a worker that has no valid lease. That lease also registers a standing GitHub
runner on the host.

The [Foundry draft](../define-foundry-orchestration/proposal.md) starts on one
workstation, before the Enrollment Broker can lease a host that has no runner. Its jobs
come from **omniGate**, so the workstation needs no standing runner.

The ratified [Rings rule](../add-omnigate-rings/specs/omnigate-rings/spec.md) also needs
a current lease before any ring sends work to a machine, and the Foundry applies the
Rings rules from its first job. Leases issued today carry no ring rights. The
[enrollment successor in PR #1389](https://github.com/opensoft/openXfactory/pull/1389) adds a lease that does, and it is approved for development and testing only.

The ratified rule on [how a machine proves itself to
omniGate](../give-omnigate-its-own-triad/specs/factory-component-assembly/spec.md) accepts
only a proof from the approved enrollment service. A host without a lease has none.

Without an exception to these three rules, the first test cannot start.

## What Changes

A **temporary host record** may stand in for a lease during a host's first tests. It is the
only exception to needing a lease, in the enrollment rule and in the Rings rule. It also proves
its host to omniGate.

| | Lease (today) | Temporary host record (new) |
| --- | --- | --- |
| Who grants it | The Enrollment Broker | The Foundry owner, by hand |
| Which hosts | Any host that passes enrollment | One named host per record, for its first tests |
| What it allows | Lane work within its trust tier | Test attempts and work on one test repository, from omniGate, with no protected data |
| How long it lasts | Renewed on a schedule | At most 30 days, with no renewal |
| How it stops early | The next renewal is refused | The Foundry owner withdraws it |
| Which worker | The one it names | The one copy of one factory worker that it names |
| GitHub runner | Registers one | Registers none |
| Ring | None today | Names one ring, the factory instance's private ring |

- **Existing hosts do not change.** All current text of the rule stays.
- **A record is not a lease.** The broker refuses it for enrollment, renewal and
  runner tokens.
- **A record cannot undo a refusal.** It does not restore a refused, expired or revoked
  lease. Its approval must name that decision and say why it no longer applies.
- **The Foundry draft sets the details.** Its
  [temporary host record](../define-foundry-orchestration/design.md#the-temporary-host-record)
  covers approval, contents, withdrawal and repeats.
- **A record also proves the host to omniGate.** In real work omniGate accepts the key that
  a current record names, for that one host and only for the work that the record allows. The
  record does not count in omniGate's two test modes. Every other machine still needs a proof
  from the enrollment service.
- **The record replaces only the lease check and that proof.** The lease check includes the
  lease's link between a worker and its host. Ring membership, the node owner's selection
  and limits, consent, isolation and data checks all still apply. A record never serves
  a community ring or a volunteer's machine.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`worker-enrollment-broker`](specs/worker-enrollment-broker/spec.md) changes "A
  below-floor or lease-less worker fails closed". It adds one paragraph and two
  scenarios. All of its current text stays.
- [`omnigate-rings`](specs/omnigate-rings/spec.md) changes "Enforced source and data
  boundaries". It adds one paragraph and four scenarios. All of its current text stays.
- [`factory-component-assembly`](specs/factory-component-assembly/spec.md) changes "A test
  never starts real work". It adds one paragraph and two scenarios. All of its current text
  stays.

## Impact

- **No schema changes.** The released lease, request and grant stay as they are, and
  none of them can carry a temporary host record. omniGate stores the record and creates
  no Rings binding from it. Only the Foundry owner can create, change or withdraw it.
  The candidate Rings examples refuse a machine without a binding, so their owner needs
  to add a way to show a temporary host record. That work stays with the Rings owner.
- **omniGate and omniManager** check the record in place of a lease. That work and its
  tests belong to the Foundry.
- **The Enrollment Broker** keeps refusing anything that is not an enrollment. It will
  later need to lease a host that has no GitHub runner, for its ring. The
  [enrollment successor in PR #1389](https://github.com/opensoft/openXfactory/pull/1389) proposes that lease. Its release ends the need for new records.
- **The [clearing boundary](../add-clearing-dispatch-boundary/proposal.md)** is
  unchanged. A governed host still needs it to admit a job.

This draft closes after the enrollment change, the Rings change and omniGate's own change,
because it edits a rule that each of them adds. It also closes after the Foundry draft, because
its text names a requirement there. None of them has to wait for this draft to close.

This draft approves no host, record or test. See the
[review and delivery tasks](tasks.md).
