# Feature 050 · Headless factory profile

Status: draft
Kind: implementation specification
Created: 2026-12-21
Feature branch: `050-headless-factory-profile`

Brett Heap ratified [DTN-027](../../openspec/changes/standardize-headless-api-first-factories/review/ratification.md)
at `990ef6ef921613ff839fae81eda6350d1a6ee6aa`. This is its sole upstream implementation
feature. The [eight-phase design](../../openspec/changes/standardize-headless-api-first-factories/design.md#phased-migration-plan)
and [governance handoff](../../openspec/changes/standardize-headless-api-first-factories/tasks.md)
control advancement. Work starts with the owner’s decision and three dated source observations.
No domain adoption or release has been accepted by that decision.

## User scenarios and testing

### User story 1 · Recover work from a different client (Priority P1)

As a factory integrator, I need to discover and submit authorized work, then recover its
outcome with a different client after an outage. This is the smallest useful contract.
Test it independently on an opaque resource with no domain fields or live services.

1. **Given** an authorized reader and a read-only peer, **when** each discovers actions,
   **then** only available actions and current revisions appear and the peer cannot write.
2. **Given** one admitted request, **when** the reply is lost and the client reloads using
   an alias, **then** the original handle survives and changing purpose conflicts.
3. **Given** a stalled writer with an uncertain send, **when** a successor obtains ownership,
   **then** an earlier acceptance is reconciled, a proven safe retry uses the original
   identity, and an unprovable effect stays suspended.

### User story 2 · Demonstrate independent operation (Priority P1)

As a domain maintainer, I need a repeatable way to prove the advertised behavior against a
running factory. A static declaration alone cannot establish it. Test an isolated conforming
fixture beside a deliberately defective variant.

1. **Given** a running factory without UI assets, **when** a schedule fires and a client
   disconnects, **then** one effect completes, a different permitted reader can find its
   evidence and a revoked reader cannot.
2. **Given** a recorded success, **when** the harness replays it or conceals a duplicate
   effect, **then** the verifier detects the wrong run or count and refuses promotion.
3. **Given** a previously conforming domain, **when** it opts in, **then** it keeps its
   released checks and acquires a blocking architecture check from the verified profile.
   An undeclared domain on an opt-in edition retains its prior obligations.

### User story 3 · Qualify the engineering pilot (Priority P1)

As the engineering owner, I need a precise evidence request for continuing QA work while
the Dashboard changes. Test the brief and its acceptance rules using synthetic owner reports.

1. **Given** a lost InkRouter acknowledgement and worker restart, **when** a second client
   retrieves the receipt, **then** it shows one governed effect and Portfolio remains the
   sole QA execution authority behind the API.
2. **Given** a passing headless rehearsal, **when** integrated review, creating-browser
   proof or unattended scoped billing evidence is missing, **then** the pilot remains held.

### User story 4 · Qualify the operations pilot (Priority P2)

As the operations owner, I need to replace the console while keeping report access isolated
and collectors active. Verify a report-only submission independently of the engineering pilot.

1. **Given** four distinct report audiences, **when** two tenants request totals and
   exports, **then** no cached row, unavailable source or aggregate crosses the allowed scope.
2. **Given** a checkpointed collector, **when** the console disappears and the worker
   restarts, **then** the single observation survives and a report grant cannot mutate infrastructure.

### User story 5 · Qualify the synthetic medical pilot (Priority P2)

As a custody reviewer, I need to check purpose-specific access without receiving clinical
data. Exercise a synthetic snapshot report under its own approval.

1. **Given** consent is withdrawn during assembly, **when** a worker resumes, **then**
   partial outputs are quarantined and a second reader cannot obtain a revoked result.
2. **Given** a complete synthetic rehearsal, **when** a report claims broader access,
   **then** only the approved fixture scope can pass and the broader claim is refused.

### User story 6 · Upgrade or reverse safely (Priority P3)

As a release owner, I need a defensible decision on publication while existing consumers can
retain compatible versions. Test a synthetic release dossier by withdrawing one input at a time.

1. **Given** three reviewed pilot reports, **when** the final profile changes, **then**
   dependent evidence must be refreshed before a release candidate can proceed.
2. **Given** a withdrawn prior client or a gap in usage observations, **when** the owner
   requests rollback or retirement, **then** an ineligible target or incomplete window blocks it.
3. **Given** a valid additive release, **when** compulsory adoption is deferred, **then**
   opt-in use continues and no new default or mandate takes effect.

### Edge cases

A missing key after client reload, a silent caller after restore, conflicting aliases,
a late callback, loss of the decision sink after dispatch, a missing predecessor and
a dormant scheduled caller each require an explicit verdict. Separate an unavailable
dependency from unsupported work, refusal from contention, and human disposition from proof
of completion. The [acceptance matrix](traceability.md) identifies each adversarial case.

## Requirements

### Functional requirements

The first fifteen requirements correspond in order to the five OpenSpec deltas in the
matrix. The last five describe the approved handoffs. A domain requirement means the
upstream profile defines and tests the behavior and the adopting owner supplies the proof.

- **FR-001** Map every shipped client request to an independently callable versioned
  operation or explicit adapter. Publish supported versions, eligibility, revisions, input
  bounds, preconditions, examples, compatibility, bounded retries and mapped outcomes.
  Refuse unknown roles, operations and revisions.
- **FR-002** Apply the same current decision on every equivalent path including schedules
  and adapters. Bind approval to intent and revision. Deny unavailable authority, stale
  revision or revoked permission. Record decisions durably before acting. Suspend a
  post-dispatch recording failure. A later grant cannot revive a definitive refusal.
  Follow-up work must reenter admission and advisory clients cannot command.
- **FR-003** Verify the intersection of client, effective actor, tenant, target, subject,
  purpose and grants at use. Preserve browser safeguards and distinct machine grants.
  Require a verified human for human-only decisions on any conforming client. Silence
  blocks a parked decision. Filter before returning any aggregate, cache, export or evidence.
- **FR-004** Start and run without any UI. A read cannot initialize records or claim
  work. Give schedules a dedicated principal, owner, deterministic occurrence identity
  and missed-run policy. Enforce declared progress bounds across unrelated scopes and
  clear stale local failures after verified peer completion.
- **FR-005** Resolve aliases before durable key reservation. Bind canonical intent,
  persist the operation, original correlation, provider reference and dispatch obligation
  together before acknowledgement. Preserve unresolved bindings across reload and expiry.
  Distinguish conflict, contention and expiration. Restore from independent history or
  keep the affected scope suspended.
- **FR-006** Fence each writer and checkpoint before sending. Recheck current authority
  and ownership at dispatch. Reconcile acceptance without resending. Permit an uncertain
  retry only under covering provider deduplication or confirmed fencing followed by
  authoritative non-acceptance of every earlier attempt. Otherwise suspend for human
  disposition. Keep credentials ephemeral and verify restored results and pending markers.
- **FR-007** Let an independently authorized client list unresolved and recent operations,
  retrieve scoped evidence and verify completion including cleanup. Recheck access on each
  read, even after a lost handle or client replacement.
- **FR-008** Isolate presentation assets and approved bindings from storage, provider
  execution and worker ownership. Route private requests before fallback and preserve
  trusted callbacks and saved links without the UI.
- **FR-009** Verify all supported six-part combinations forward and backward. Preserve
  pending work. Require immutable prior releases or documented first-release withdrawal.
  Reject withdrawn components and require eligible alternatives. Route managed changes
  through the managing owner.
- **FR-010** Retain aliases and adapters until every caller has an owner, migration,
  parity and restoration proof. Require uninterrupted observation of zero calls across
  the agreed window covering the longest cadence, including unknown callers.
- **FR-011** Provide independently verifiable offline validation, tracking and recovery
  artifacts with declared inputs, outputs, supported versions, identities, withdrawals
  and behavior examples.
- **FR-012** Prove equivalent decisions in two independent languages on shared published
  tables, pinned vectors and generated faults. Refuse any weaker overlay.
- **FR-013** Require an active verifier with its own requests, unpredictable challenges,
  provider observations, positive control, seeded defect and isolated fault schedule.
  Verify pilot and bundled pins at the proper stage. Block incomplete checks, invalid
  holds and premature enforcement.
- **FR-014** Bind each result to approved scope, callers, environments, combinations,
  evidence, control counts, residual gaps and reversal. Only an explicitly approved
  fixture scope may pass on synthetic evidence alone.
- **FR-015** Preserve the released four-member conformance pack. A declaring domain
  adds a fifth blocking check, separately pinned until adopting the bundled profile.
  Copied, omitted or failing checks cannot satisfy the gate.
- **FR-016** Retain the verified register, owner decision and exact revision as the
  baseline. Require complete pilot-specific inventories at each pilot’s entry.
- **FR-017** Issue the engineering handoff and evaluate integrated recovery, review
  closure, Dashboard replacement, scoped billing and separate browser proof.
- **FR-018** Issue the operations handoff and evaluate report isolation, machine scope,
  collector takeover, compatibility and console-only reversal.
- **FR-019** Issue the synthetic medical handoff and evaluate separate authorities,
  purpose, consent, provenance, revocation, one custody history and restricted claims.
- **FR-020** Distinguish a provisional landing, an additive release and a later mandate.
  Require separate release evidence, affected retests and owner decisions. Preserve
  existing obligations when publication or compulsory adoption is deferred.

### Key entities

The [data model](data-model.md) relates an operation and its attempts to an actor, intent,
owner generation and evidence. A versioned declaration selects artifacts and permitted
combinations. An independently reviewed pilot report covers a named scope. A hold records
outstanding obligations and its next review.

## Success criteria

### Measurable outcomes

- **SC-001** All 13 approved input digests match the approved tree. All 15 requirements
  and 78 distinct scenarios have an accountable task and a falsifiable test.
- **SC-002** Both interpreters agree with every expected decision, including refusals.
  Missing, duplicate and unrecognized cases fail. A divergent seeded schedule is detected.
- **SC-003** Every inventoried client action is mapped and independently callable.
  All supported paths agree across the five decision outcomes for each operation.
- **SC-004** For each accepted effect, provider observations show one committed effect
  and the original identity through the specified faults. Refusals produce zero effects.
  Uncertain attempts produce no unsafe resend. Independent work meets declared deadlines.
- **SC-005** A conforming target passes. Every required negative control fails for its
  expected reason. No omitted, skipped, replayed or unverified case counts as success.
- **SC-006** For each pilot, every caller, authority, adapter and schedule has a case
  or an explicit blocker. Three scoped briefs and three separately adjudicated owner
  outcomes are required before additive publication can advance.
- **SC-007** Every supported transition has a verified reversal or blocks. All
  retirement windows cover the longest cadence without gaps. No withdrawal is selected.
- **SC-008** Old pins retain four checks, declaring pilots run four plus one and
  bundled adopters run five from one pin. Missing releases, approvals or fresh evidence
  never advance adoption.

## Assumptions and limits

Owners choose their languages, storage, user interfaces, role bindings and tighter policies.
The neutral profile supplies no hosted service, common database, credentials or SDK generator.
The [clarification record](clarify-questions.md) fixes the boundaries used here. The three
pilot names describe owners of evidence, never required domain vocabulary in the profile.
