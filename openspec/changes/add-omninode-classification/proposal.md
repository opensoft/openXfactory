---
Status: draft
Authored: 2026-12-26
Kind: governance
code_surface: openxFactory (a new omniNode record schema with examples and validation, and a dated amendment to `docs/omniworker-naming.md`; all of it after ratification)
target_release: deferred-allocation (the next additive contract bundle, numbered at the cut per docs/contract-versioning-policy.md)
---

# Name the machines omniNode and record how each one is held

## Why

Shared CI will run on machines the organization owns and, later, on machines
other people donate. A donor might give a whole machine or share part of one.
Before sending work to a machine we need to know who owns it, whether anyone
else is using it, and who can administer it.

The [worker enrollment contract](../../../contracts/worker-enrollment/README.md)
records `managed`, `estate` and `trust_tier`. It ties `managed: true` to the
fleet estate and `managed: false` to volunteered hardware. It has no field for
dedicated or shared use, for ownership apart from management, or for who holds
administrator access. A donated machine that we administer in full cannot be
described accurately today.

There is also no agreed name for the machine itself. The ratified
[omniWorker record](../../../docs/omniworker-naming.md) names the worker-host
product, and its amendment A2 also uses that word for the machine.

## What Changes

- Name any machine that offers capacity to the xFactory system an **omniNode**.
  omniWorker stays the name of the software installed on it.
- Record three facts for every omniNode: `owner` (`ours` or `donated`), `use`
  (`dedicated` or `shared`) and `admin` (`ours`, `owner` or `both`).
- Decide private-work eligibility from ownership. A donated omniNode never
  receives private-repository work, even when we administer it.
- Keep owned and donated omniNodes in separate runner groups. Expose `use` as a
  runner label so that a job can ask for a dedicated machine.

## Not in this change

- No released contract, runner, label or runner group changes. GitHub groups are
  set up separately by the enterprise owner.
- The `omniworker` label, `svc-omniworker`, the `xfactory-…` runner groups and
  the enrollment contract's `estate` and `trust_tier` values keep their meaning.
- An owner's CPU, memory and schedule limits stay with
  [Omnigate Rings](../add-omnigate-rings/proposal.md).

## Capabilities

### New Capabilities

- `omninode-classification`: the machine name, its three recorded facts, and the
  work and grouping rules that follow from them.

## Impact

- Realization adds one record schema, examples and validation, plus a dated
  amendment to the naming record.
- Existing enrollment records stay valid. The new record refers to a host by its
  existing `host_id`.
