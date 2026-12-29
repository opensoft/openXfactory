## Purpose

Keep scheduled and accepted work recoverable across client loss, process failure and ownership
transfer without relying on interactive startup.

## ADDED Requirements

### Requirement: Factory operation survives complete UI removal

A factory SHALL start, become ready for its declared operations and continue authorized
scheduling, reconciliation and recovery with all interactive clients and UI assets absent. A
read or client startup MUST NOT initialize domain records, run a scheduled effect or acquire
worker ownership. Readiness SHALL distinguish unsupported or unavailable work from healthy
work.

Each schedule SHALL run under a dedicated machine principal with a named accountable owner,
admit each occurrence through durable admission under a deterministic occurrence key and
declare its missed-occurrence policy.

Each independently scheduled scope SHALL publish a progress deadline. Blocking one provider
MUST NOT stop queue discovery or progress in unrelated scopes. Readiness MUST reflect actual
progress and shared dependencies. After a successful scan, completed work MUST cease to count
as a local failure even when another owner completed it.

#### Scenario: Every UI is offline during a scheduled operation

- **WHEN** the service starts without UI assets on a store that no interactive client has touched and an enrolled schedule becomes due
- **THEN** the API remains available and exactly one authorized worker owns the scheduled effect
- **AND** refreshing a view or restarting a client creates no additional effect

#### Scenario: The scheduler restarts at the due time

- **WHEN** the scheduler stops and restarts while an occurrence is due
- **THEN** that occurrence is admitted once under its deterministic key and produces one effect
- **AND** occurrences missed during a longer outage follow the schedule's declared missed-occurrence policy

#### Scenario: Unavailable work is not reported healthy

- **WHEN** a schedule's accountable owner is revoked or a required worker is absent
- **THEN** readiness reports the affected operations as blocked or unavailable
- **AND** unaffected operations continue to report healthy

#### Scenario: An unrelated provider stalls

- **WHEN** the driver holds one submission open, admits a command in another scope and makes an independent schedule due
- **THEN** both independent scopes progress within their declared deadlines without a duplicate submission
- **AND** a scope that cannot progress because of a shared dependency reports unavailable

#### Scenario: A peer completes a failed claim

- **WHEN** one worker fails to claim an operation and another completes it before the next successful scan
- **THEN** the first worker clears the stale failure for that operation and retains unrelated job failures

### Requirement: Durable admission and stable replay

A durable command MUST bind a stable key to a tenant, effective principal, operation, the
canonical governed target after alias resolution and canonical intent, including applicable
subject, purpose, protected revision and selection. Before acknowledging acceptance the
factory SHALL atomically persist an operation identity, original correlation, one provider
reference used for both dispatch and reconciliation, and a recoverable dispatch obligation.
The published retry and retention policy MUST preserve unresolved work. A changed intent under
the same key MUST be distinguished from ordinary contention.

The factory MUST retain the key, canonical intent and original identities while any obligation
remains unresolved, including after a lost reply. Only settlement starts the terminal replay
window. After that window the factory MUST distinguish expired keys from unused keys with a
durable expiry record or verifiable key lifetime. An expired retry MUST return a distinct
expired outcome without admitting new work. Unprovable freshness MUST block admission.

After a restore the factory MUST suspend affected admission, dispatch and scheduled effects.
Evidence independent of the restored state MUST bound all issued generations and identify
every accepted or attempted operation since the snapshot, including callers that never
reconnect. Before resuming, fence older owners with a generation above that bound, reconcile
each gap by its original provider reference and restore replay and expiry records. Missing or
incomplete evidence MUST keep the affected scope suspended.

Clients MUST persist the scoped key before the first send and reuse it across reload and lost
acknowledgement until they recover the original outcome. A new transport request ID MUST NOT
replace that key. A provider-assigned receipt MAY be attached later to the same durable
provider reference.

#### Scenario: An acknowledgement is lost

- **WHEN** a caller disconnects after durable admission and an independently authorized client retries for the same principal and intent
- **THEN** the factory returns the original operation identity and correlation without a second dispatch obligation

#### Scenario: A key is reused with changed intent

- **WHEN** an otherwise authorized retry changes the protected selection or revision under an existing key
- **THEN** the API reports a stable idempotency conflict and preserves the original operation

#### Scenario: One intent arrives through several aliases

- **WHEN** an authorized caller retries the same intent with one key through each alias of the same governed target
- **THEN** every retry returns the original operation identity
- **AND** the provider observes one effect

#### Scenario: A key is reused with a different purpose

- **WHEN** an otherwise authorized retry changes the subject or purpose under an existing key
- **THEN** the API reports a stable idempotency conflict and records the refused attempt
- **AND** the original operation and its purpose are unchanged

#### Scenario: A retry arrives after key retention

- **WHEN** a caller retries a completed command after its key's published retention has passed
- **THEN** the API returns a distinct expired outcome
- **AND** no new operation is admitted and no effect occurs

#### Scenario: The store is restored to an earlier state

- **WHEN** the store is restored to a state that predates accepted operations and callers replay their keys
- **THEN** the factory advances the owner generation and reconciles the gap by original identity before admitting work
- **AND** the provider observes no second effect for any replayed operation

#### Scenario: A reply is lost across a reload and retention boundary

- **WHEN** an admitted operation remains unsettled beyond the normal retention interval and a fresh client retries with the saved key and a new transport ID
- **THEN** the factory returns the original operation and correlation with no second dispatch
- **AND** after settlement and terminal retention the same key returns expired

#### Scenario: An accepted effect is missing from a restored store

- **WHEN** the store is restored before an acknowledged operation, the caller never reconnects and the old worker resumes
- **THEN** the factory uses independent records to fence the old owner and reconcile the original provider reference before resuming
- **AND** a missing generation bound or incomplete operation inventory keeps admission and dispatch suspended

### Requirement: Exclusive recovery of uncertain work

Each responsibility SHALL have one current writer with a persisted checkpoint and a generation
that prevents stale owners from committing. The worker MUST use the applicable governed job
and execution records. An owner MUST checkpoint each attempt under its generation before
sending and MUST verify ownership at the final effect boundary. If a prior owner may have sent
or may still send an effect, the replacement MUST reconcile it by original identity. It MAY
resend an unresolved attempt only under durable provider deduplication on the original
operation identity covering every outstanding attempt, or after the provider confirms a fence
rejecting all earlier generations and authoritative readback then proves non-acceptance for
every earlier attempt, including in-flight requests. Generation validation alone, a stale
lookup miss or the end of a lease MUST NOT authorize a resend. If neither guarantee holds, the
owner MUST suspend the operation for disposition. A confirmed effect MUST be reconciled
without another send.

Disposition SHALL be a human-only decision by a role the domain names, recorded against the
operation. It SHALL yield a distinct outcome, resolved by disposition, that MUST NOT be
reported as verified completion.

Provider credentials SHALL reach the worker by reference in ephemeral job scope under
`credential-contracts`. Checkpoints, dispatch records and evidence MUST NOT contain credential
material.

The owner MUST recheck its authority and generation after asynchronous preparation immediately
before dispatch. Recovery MUST restore and verify the domain result and any pending markers
before settlement and reporting readiness.

#### Scenario: A worker fails after external acceptance

- **WHEN** a replacement takes responsibility and the previous owner later returns
- **THEN** only the current generation can commit the reconciled result
- **AND** the provider observes a single effect and the original operation remains queryable

#### Scenario: The provider cannot prove the outcome

- **WHEN** the prior attempt may have reached the provider and safe replay cannot be established
- **THEN** the operation remains pending reconciliation with no automatic duplicate or success claim

#### Scenario: A stalled owner resumes after takeover

- **WHEN** the owner stalls between its ownership check and the provider send, a replacement takes responsibility and the first owner then resumes
- **THEN** the provider records at most one effect, and a replacement sends only with verified deduplication or authoritative absence after fencing
- **AND** for any other provider the replacement sends nothing and the operation is suspended for disposition

#### Scenario: A human disposes of unprovable work

- **WHEN** a suspended operation's outcome cannot be established and the domain-named role records a disposition
- **THEN** the operation ends as resolved by disposition with that decision on its record
- **AND** it is never reported as verified completion and a machine attempt to dispose of it is refused

#### Scenario: A worker fails while holding a credential

- **WHEN** a worker that fetched a provider credential crashes and a replacement takes over
- **THEN** the replacement fetches the credential under its own identity
- **AND** no credential material is found in the checkpoint, dispatch record or evidence

#### Scenario: A provider accepts before takeover but the acknowledgement is lost

- **WHEN** a generation-only provider accepts an effect, loses the reply and returns a stale miss to its successor
- **THEN** the replacement suspends without a second send even when its generation is valid
- **AND** later verified acceptance settles the original operation and restores dependent state before readiness

#### Scenario: An earlier request reaches the provider during takeover

- **WHEN** the driver delivers the old request once just before the provider fence and separately just after it on fresh fixtures
- **THEN** the earlier acceptance is reconciled in the first case and the late request is rejected in the second
- **AND** only authoritative non-acceptance after fencing permits the successor to send in the second case

#### Scenario: Ownership changes during policy evaluation

- **WHEN** the job loses its lease while awaiting authorization or preparing the provider request
- **THEN** the former owner cannot dispatch or settle after it resumes

### Requirement: Independent verified evidence

A newly authorized reader SHALL be able to retrieve progress, outcome, permitted evidence and
applicable cleanup by operation identity without the submitting client. Completion MUST
require verified evidence for that operation, including required cleanup. The API MUST
withhold evidence after loss of the reader's authority.

An authorized reader SHALL be able to list unresolved and recent operations for its permitted
scope and target without holding an operation identity.

#### Scenario: A second client reads after the first disconnects

- **WHEN** a reader with independently verified scope retrieves the original operation after restart
- **THEN** the result preserves its original identity and references only its verified evidence
- **AND** missing required cleanup or an unrelated receipt cannot produce a passing outcome

#### Scenario: A client lost its handle

- **WHEN** a client fails before saving its key or operation identity and a fresh authorized client lists unresolved operations for the target
- **THEN** the pending operation appears with its original identity
- **AND** the list contains only operations the reader is entitled to see

#### Scenario: The reader's authority is withdrawn

- **WHEN** a reader who retrieved evidence loses the applicable grant, consent or approval
- **THEN** later reads of that evidence are refused
- **AND** the refusal is indistinguishable from the one given for a nonexistent operation
