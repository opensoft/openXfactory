# Data model for Omnigate Rings

Status: draft
Kind: design
Date: 2026-12-23

## Record rules

Use opaque, case-sensitive IDs scoped by issuer. Every top-level record has
`kind` and `schema_version`. For fixtures use `"candidate.1"` to identify
this draft grammar. Release versions are allocated separately. Reject duplicate
keys, unknown fields, dangling references and revisions outside the negotiated
set. Revisions increase on change. Times are UTC RFC 3339 instants. Validity
is inclusive at the start and exclusive at expiry. Evaluate at an explicit
instant against the latest authoritative state. An unavailable authority
cannot establish eligibility.

## Relationships

| Kind and key | Required facts and constraints |
| --- | --- |
| `participant` · person | Verified provider instance and subject, link proofs and status. One verified subject resolves to one person. Email alone cannot join accounts. |
| `ring` · ring | Class, steward, owning instance or community, admission mode, supported sources, work classes, trust tiers, data policy and terms revision. One default private ring per purchased instance. Distinct community IDs even for the same publisher. |
| `invitation` · invitation | Issuer, recipient binding, ring, permitted use, expiry and consumed or revoked state. Store a reference to proof only. |
| `membership` · person and ring | Invitation or application reference when required, steward decision, affiliation condition, accepted terms, generation, revision, status and validity. A new generation follows departure. |
| `installation` · installation | Device, verified owner, route, trust tier, mandatory policy, package evidence, desired configuration, local checkpoint, setup state and last reconciled revision. All workers on a device share one budget. |
| `consent` · decision | Owner, device, installation, purpose, permitted changes, reporting, release compatibility, scope digest, revision and validity. Separate purposes for installation and work. Work binds exact selections, terms and limits. |
| `plan` · device and revision | Owner offer, schedule, idle and battery rules, approved selections, status and applied revision. A selection names ring, installation, membership generation, work consent, terms, profiles, share, slot ceiling and any narrower schedule. Each ring occurs at most once per device plan. |
| `qualification` · installation, ring and profile | Runtime, release, policy and isolation revisions, harmless test grant, expected and actual result, limit check, wrong-source refusal, return receipt, status and expiry. |
| `binding` · installation and lease | Broker profile, qualified worker, allowed ring bindings, parent revisions and expiry. All positive examples assume a synthetic approved successor. |
| `attempt` · job and attempt | Immutable job identity, source, tenant if applicable, ring, device, installation, worker, profile, input references, destination, validity, relevant authority revisions and reservation. No rebinding. |
| `gate` · attempt, stage and issuer | Release to a trust tier, execution containment or domain verification. Each records independent evidence reference, scope, outcome, revision and expiry. |
| `reservation` · attempt | Device, ring, plan revision, resource charge including overhead, slots, lifecycle and reclamation evidence by resource. One active reservation per attempt. |
| `control` · affected scope and revision | Requester, action, deadline when draining, effective restriction, host acknowledgement and outstanding cleanup. A disconnected host cannot acknowledge enforcement. |
| `usage` · scope and interval | Current charges, CPU milliseconds, peak memory bytes, storage bytes, job counts, state and reason. Scope selects which values an authorized caller can see. |
| `receipt` · operation ID | Authenticated actor, operation, scope, payload digest, evaluation time, revision, outcome and reason. No payload or transferable grant. |

## State transitions

- A person moves from unverified to verified after proof. A verified person
  may have zero memberships and zero installations. Public descriptions
  remain separate from authenticated records.
- Membership starts pending. A private invitation or moderated application
  needs its required authority and personal acceptance. An open community
  still requires acceptance. Denied, suspended, expired, revoked and left
  states allow no work. Lost affiliation suspends the corresponding record.
  Changed terms block affected selection until accepted and approved again.
- Installation proceeds from eligible to awaiting approval, preparing,
  optionally restart pending, then qualifying. Refusal or failed checks block
  progress. Resume by request ID after checking owner, signed release, policy
  and expiry again. Withdrawal ends setup. Preserve unrelated distributions.
- A compatible ready installation can still have **zero** ready ring/profile
  pairs. A pair moves from untested through testing to ready only after all
  qualification checks. Missing proof leaves it unqualified. Failed proof
  blocks it. Expiry or a relevant change invalidates readiness.
- An attempt moves from offered to reserved, running, terminated and reclaimed.
  An unstarted reservation can close once zero use is confirmed. Track result
  acceptance separately. Cancellation or timeout alone cannot free capacity.
- Preserve desired restrictions, applied limits and pending cleanup separately.
  Reconcile them before resuming after reboot or reconnection. Stale evidence
  cannot overwrite a newer restriction.

## Capacity arithmetic

Represent CPU in millicores (1,000 per core), memory and managed storage in
bytes, concurrency in whole slots and shares in integer basis points. Parse
a percentage as unsigned decimal text with at most two fractional digits.
Reject exponents, extra precision, negative values, unknown units and values
above 100%. Use exact integer arithmetic for products. Serialize integers in
the common safe range 0 through 9,007,199,254,740,991. Reject overflow.

For each resource let `D` be the minimum of the approved offer, current
policy and safe capacity after host reserve. Refuse an infeasible new offer.
On pressure, recompute downward. For an executor quantum `q > 0` and share
`b`, the ceiling is `q × floor(floor(D × b / 10000) / q)`. An unassigned
fraction or rounding remainder belongs to the owner. Count paused selections
in the sum. Evaluate slot ceilings independently. A selection must fit every
required resource and both slot limits, including existing usage and overhead.

Validate the entire proposed device revision before replacing the prior one.
Compare and reserve both sets of counters in one transition. Keep a charge
against the device and original ring even after that selection is removed.
Once termination is verified, release CPU, memory and slots once. Keep retained
bytes charged until verified reclaimed. If termination is uncertain, hold
all uncertain capacity. Invalid edits and duplicate operations change neither
counter set. Further rules are in the [decision contract](contracts/decisions.md).
