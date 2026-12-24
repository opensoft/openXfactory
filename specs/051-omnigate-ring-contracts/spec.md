# Feature 051 · Shared contracts for Omnigate Rings

Status: draft
Kind: implementation specification
Created: 2026-12-23
Feature branch: `051-omnigate-ring-contracts`

Brett Heap [ratified the proposal](../../openspec/changes/add-omnigate-rings/review/ratification.md)
at [911804c8a](https://github.com/opensoft/openXfactory/commit/911804c8ad9d9e9e10bc6609d2a28e0d35f0c2f8).
The [handoff](../../openspec/changes/add-omnigate-rings/tasks.md) assigns one upstream
feature to openXfactory. Its deliverable is a versioned set of shared records,
decision rules and repeatable examples. Each participating factory must be able
to tell whose work is allowed, how much capacity it can use and why a request
was refused. The [scenario map](traceability.md) identifies the evidence due.

## User Scenarios & Testing

### User Story 1 · Join as an individual (Priority P1)

As an independent contributor, I want to sign up, see who is asking for work
and decide separately whether to install the app and whether to run any jobs.

**Why this priority**

A person must be able to start without an employer. Installing the app must
leave them in control of their device.

**Independent test**

Compare a verified volunteer, an unverified visitor and a managed device.
Review their enrollment decisions without contacting a live tenant.

**Acceptance scenarios**

1. **Given** a person with a personal email and no employer, **when** they verify the account, **then** they can discover open communities and obtain the signed app with zero memberships and zero device grants.
2. **Given** an offer to prepare an eligible device, **when** the owner approves installation alone, **then** approved setup may proceed and all ordinary work is refused.
3. **Given** a managed device whose policy blocks participation, **when** a user attempts the personal route, **then** the restriction stands and neither route activates.
4. **Given** setup waiting for a restart, **when** the owner withdraws permission before resuming, **then** the installation must stop before further changes or job delivery.

### User Story 2 · Serve selected customers and communities (Priority P1)

As a person contributing to two customers and a shared community, I want one
account and a distinct selection on every computer. Each customer should see
only its own membership, work and outcomes.

**Why this priority**

A misplaced job could release a customer's data to an unrelated machine.

**Independent test**

Use two synthetic customer instances with the same display name, three
communities, two device plans and one expired invitation. Change one source
while all other evidence remains fixed.

**Acceptance scenarios**

1. **Given** a repeated purchase event for one instance, **when** its private ring is provisioned twice, **then** both outcomes identify one ring distinct from the other customer's ring.
2. **Given** two valid private admissions and three community choices, **when** the office device selects only the first customer, **then** the office device accepts only that source, including when its queue is empty.
3. **Given** a private job presented as community work, **when** the owner belongs to both, **then** the job is refused before release of any input and the refusal identifies the scope mismatch.
4. **Given** one device approved for several sources, **when** only one profile passes its harmless test, **then** only that ring and profile can become ready.

### User Story 3 · Set an enforceable share (Priority P1)

As an owner, I want to see the physical limits behind each percentage and
know that simultaneous jobs cannot consume more than I offered.

**Why this priority**

A percentage without an enforceable device ceiling would leave the owner
unable to predict total use.

**Independent test**

Use the following whole-device offer with three concurrent job slots.
Compare the same plan with one lower limit, an idle source, two simultaneous
attempts and a repeated reservation.

| Ring | Share | CPU core equivalents | Memory | Managed storage | Job ceiling |
| --- | ---: | ---: | ---: | ---: | ---: |
| Private A | 50% | 4 | 8 GiB | 40 GiB | 2 |
| Community A | 25% | 2 | 4 GiB | 20 GiB | 1 |
| Community B | 12.5% | 1 | 2 GiB | 10 GiB | 1 |
| Community C | 12.5% | 1 | 2 GiB | 10 GiB | 1 |

**Acceptance scenarios**

1. **Given** eight CPU cores, 16 GiB memory and 80 GiB storage, **when** the owner confirms this split, **then** all twelve limits match the table and the device still permits only three simultaneous jobs.
2. **Given** two eligible jobs and one remaining slot, **when** both request it, **then** only one starts and a retry cannot consume another slot.
3. **Given** 60% and 25% allocated, **when** the second ring goes idle, **then** the first remains capped at 60% and 15% stays unassigned.
4. **Given** a valid plan, **when** an edit totals 101% or uses an outdated revision, **then** the edit fails in full and the last valid plan remains in force.

### User Story 4 · Stop participation safely (Priority P1)

As an owner or steward, I want to distinguish a temporary pause from
withdrawing access and see which restrictions have taken effect.

**Why this priority**

People must be able to end a commitment without removing other valid work
or relying on a disconnected device to acknowledge the request.

**Independent test**

Revoke one membership across two devices while one device is offline.
Introduce a late result and a delayed cleanup report for the revoked source.

**Acceptance scenarios**

1. **Given** two approved devices, **when** one ring is disabled on one device, **then** its grants there stop while membership and the other device remain unchanged.
2. **Given** a pause, **when** a device restarts, **then** admission remains closed until explicit resume and current eligibility checks.
3. **Given** a revoked membership, **when** an offline device returns with a result, **then** that result is refused and cleanup must be confirmed separately. Other rings retain their original limits.

### User Story 5 · Demonstrate compatibility across factories (Priority P2)

As a factory maintainer, I need to compare local decisions against the same
approved examples before enabling participation.

**Why this priority**

Adoption depends on consistent evidence across independent products.

**Independent test**

Give two consumers identical synthetic records, including earlier worker
leases. Compare their outcomes, reasons and resource totals.

**Acceptance scenarios**

1. **Given** an existing fleet or volunteer lease, **when** a consumer receives no approved ring binding, **then** existing rights stay unchanged and the lease grants zero new ring access.
2. **Given** an unknown revision or missing evidence, **when** a consumer evaluates it, **then** it returns an explicit refusal with no release of data or work.
3. **Given** an approved example and its single-change refusal case, **when** consumers report their decisions, **then** a reviewer can identify any disagreement without accessing private records.

### Edge Cases

- The same person may have several linked identities. Reusing an email address alone cannot prove identity, ownership or invitation rights.
- Device authorization can expire during setup, between reservation and delivery, or before result acceptance. Each decision uses current authority.
- An accepted job may outlive a schedule window or lose its required isolation. Stop or suspend it under the disclosed policy. Do not offer uncertain capacity again.
- A small positive share may round down below the minimum usable amount. Report the constraint and wait. A missing or unenforceable limit cannot be treated as unlimited.

## Requirements

### Functional Requirements

- **FR-001** The participation contract MUST allow anyone to verify an individual account through a personal signup route. Registration, identity linking, organizational affiliation and discovery confer no device rights. Public descriptions must exclude private rings, rosters and queues.
- **FR-002** The intake contract MUST distinguish personal participation from tenant management before consent. Preserve the existing Microsoft management handoff, tenant authorization and compliance checks. Refuse unauthorized changes of route and packages containing reusable enrollment credentials.
- **FR-003** The installation decision MUST bind the verified owner, device, proposed configuration, reporting, release compatibility, scope and expiry. Require a verified signed release for installation or update. Keep installation and work approvals independent. A broader scope requires new consent.
- **FR-004** Setup evidence MUST distinguish eligible, awaiting approval, preparing, restart pending, qualifying, ready, blocked and withdrawn. Record safe resumption, preservation of unrelated environments and qualification for each ring and profile. Only an authorized harmless test may precede readiness.
- **FR-005** Each purchased factory instance MUST have one default private ring with a stable identity. Retried provisioning must return the original ring. A community must use a distinct identity, steward, published terms, approved work sources, admission rule and data limits.
- **FR-006** Membership MUST support concurrent private, open and moderated rings. Require acceptance by the person and the applicable invitation or steward decision. Reject invitation misuse. Pending membership has no work rights. A membership grants neither administrative authority nor general data access.
- **FR-007** Each installation MUST start with an empty selection and bind each enabled ring to an active membership, accepted terms and current owner choice. Expanded scope waits for fresh approval. Loss of a required affiliation suspends the affected membership.
- **FR-008** Each job attempt MUST identify exactly one authenticated source, tenant scope where applicable, ring, worker, installation, profile, authorization window and result destination. Recheck current authority before dispatch, input delivery and result acceptance. Reject ambiguous, stale or mismatched evidence.
- **FR-009** Data release, execution isolation and result verification MUST have separate outcomes. Community work excludes private customer inputs, patient records and customer secrets. Volunteer devices receive only non-sensitive public or expressly released inputs. Verify separation of work areas, credentials, caches and results across attempts. The owning domain decides whether to use a result.
- **FR-010** Each device plan MUST include owner limits for CPU rate, memory, managed storage, simultaneous jobs, local time zone, hours, idle use and battery operation. Apply stricter policy and safe capacity. Ring windows and integer slot ceilings may narrow availability.
- **FR-011** Each selected ring MUST have a percentage between zero and 100 inclusive with at most two decimal places. Include paused shares in the sum. Reject duplicate rings, totals over 100%, invalid units, infeasible limits and stale edits atomically. No silent redistribution, normalization or borrowing.
- **FR-012** Each ring's ceiling MUST equal its percentage of each approved resource rounded down to enforceable units. Show the amounts and unused capacity before approval. Round down again where execution granularity requires it. A zero share or inadequate resources permits no new start.
- **FR-013** Admission MUST reserve device and ring capacity together for a single attempt and count overhead and retained storage. Retry must return the prior decision without double counting. Release resources once, only after verified termination or reclamation. Reject any job whose limits cannot be enforced.
- **FR-014** Owner controls MUST distinguish pause with bounded drain, immediate stop, resume, device-specific disable, leaving across devices and installation withdrawal. Preserve restrictions through restart and reconcile before reconnecting. Revocation denies new grants and late results immediately. Rejoining never restores prior selections automatically.
- **FR-015** A lower budget MUST close affected admission immediately, show pending enforcement until confirmed and preserve unrelated limits. Increasing limits requires owner approval. Distinguish withdrawal of authority from confirmed local cleanup. Preserve unrelated accounts, files, workers and distributions.
- **FR-016** The owner MUST see per-ring current use, CPU time, peak memory, storage, job counts and reasons for inactivity. Stewards see only their ring. Decision evidence records actor, scope, operation, revision, time, outcome and reason without job content, secrets or personal files.
- **FR-017** Every shared record MUST declare its kind and version. Equivalent retries return one outcome only to the authorized requester. Conflicting reuse, an unknown required version or insufficient authority must fail closed. Earlier leases grant no new ring rights. The existing enrollment contract remains unchanged pending a separately approved successor.
- **FR-018** The shared conformance material MUST include reproducible synthetic examples with expected decisions, reasons and resource changes for both acceptance and refusal. Each example must trace to the governing requirements and evidence owner. Package qualification and independent factory adoption remain separate decisions.

### Key Entities

| Record | Decision it supports |
| --- | --- |
| Participant and installation | Who verified the account, who controls this computer and which route is authorized? |
| Ring, source and terms | Who supplies the work and which inputs are permitted? |
| Invitation and membership | Who accepted which terms, on whose authority and until when? |
| Device consent and plan | Which memberships can run here and what is their combined ceiling? |
| Qualification and lease | Which isolated profile is ready under the current rules? |
| Reservation and attempt | Which job may consume which resources, and for how long? |
| Withdrawal and cleanup | Which grants ended and which resources still await confirmation? |
| Usage and verification evidence | What was consumed, who can view it and who accepted the result? |

## Success Criteria

### Measurable Outcomes

- **SC-001** A person with no employer, purchase or invitation can complete the public signup example. It produces zero implicit memberships, device enrollments or job grants.
- **SC-002** Every one of the 36 source scenarios has an expected decision, accountable owner and identifiable evidence. All 12 source requirements include both permitted and refused or constrained cases.
- **SC-003** All twelve limits in the four-ring example match exactly. The last-slot race admits one winner, repeated requests consume no extra resources and no tested edit exceeds the authorized budget.
- **SC-004** Across two private customers, three communities and two devices, the examples release zero unauthorized inputs and accept zero foreign or revoked results. No unrelated selection or limit changes after a withdrawal.
- **SC-005** In every pause, loss of connectivity, expiry and restart example, the owner can distinguish blocked work, pending cleanup and verified readiness from the recorded outcome. No stale permission is restored.
- **SC-006** Two independent consumers of the same examples can reproduce the expected outcomes, refusal reasons and accounting totals. Existing enrollment examples retain their prior meaning and acquire no new access.

## Assumptions

- The approved [design](../../openspec/changes/add-omnigate-rings/design.md) supplies the scope. The four-way split is an illustration, never a default assignment.
- This feature defines the neutral contracts and how consumers prove agreement. The signed app, identity service, broker, enforcement, scheduling, tenant administration and factory-specific decisions have separate owners.
- Sample organizations, devices, identities and jobs are synthetic. No live device, production data, release, clinical authorization, billing or rollout is part of this feature.
- The [review checklist](checklists/requirements.md) assesses specification quality. Runtime acceptance and release evidence are due during implementation and adoption.
