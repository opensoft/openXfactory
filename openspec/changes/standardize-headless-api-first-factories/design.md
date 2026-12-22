# Headless factory architecture and adoption

Status: ratified
Ratified by: standardize-headless-api-first-factories

## Context

[DTN-027](../../../docs/domain-neutralization-candidate-register.md#dtn-027-headless-api-first-domainxfactories)
connects three different starting points. codeXfactory has a Node-based local rehearsal.
opsXfactory already serves a Python reporting API alongside assets. medXfactory has separate
patient, organization and domain authorities. Accepting a single UI, database or domain
vocabulary as the common layer would prevent reuse.

The [runtime services plan](../../../docs/runtime-services-plan.md) describes a possible
topology. The [authority model](../../specs/roles-authority-model/spec.md) controls human
decisions. This proposal standardizes externally verifiable behavior across topologies. It
builds on the [neutral job envelope](../../specs/neutral-job-envelope/spec.md), [workflow
gates](../../specs/workflow-gate-contract/spec.md), [credential
contracts](../../specs/credential-contracts/spec.md) and [managed deployment
handoff](../../specs/deployment-handoff-boundary/spec.md).

## Goals / Non-Goals

**Goals**

- Any supported client can use the factory through a documented contract. A stopped UI cannot
  halt authorized work, recovery or independent readback.
- Ship useful common code and tests once. Prove portability across languages.
- Let every domain upgrade one operation family at a time, with a tested way back.

**Non-Goals**

- A family-wide service, shared tenant store, central identity database or shared UI.
- Transferring domain policy to infrastructure, granting an agent approval powers,
  standardizing domain data models or authorizing a provider action.
- A change to the existing MCP advisory authority, job vocabulary, protected execution chain,
  domain pins, patient workflows or managed infrastructure.

## Options considered

| Option | Shape | Outcome |
| --- | --- | --- |
| A. Standards only | openXfactory publishes requirements and tests. Each domain writes its own tracking, retry and recovery logic. | Not chosen. Recovery behavior diverges and each domain repeats the same defects. |
| B. Shared contracts and components, isolated deployments | openXfactory ships schemas, decision tables, interpreters and a conformance suite. Each domain runs its own API, workers and stores. | Chosen. |
| C. Central platform | One hosted service runs admission, tracking and recovery for every domain. | Not chosen. It couples upgrades, outages and data custody across domains. |

## Decisions

### 1. Share components and contracts, isolate deployments

Standards alone would leave retry, validation and recovery logic to diverge. A central
platform would couple upgrades, outages and data custody. Option B shares deterministic code
and behavior while each installation owns its state.

```text
browser   CLI   automation   authorized tool adapter
    \      |        |              /
     versioned domain API and trusted identity adapter
                         |
           domain application services <--- scheduled work
             |            |                  and recovery
     policy and gates     |                      |
                  durable admission ---> fenced worker
                         |                      |
               status and evidence <--- domain adapter
```

Each domain owns the illustrated application and execution boundary. The API and worker may
call the same application library. A scheduler passes through the same policy boundary as a
command. A browser, CLI or agent has no privileged side door. A legacy adapter translates a
supported request to the same decision and operation.

| Owner | Deliverable | Boundary |
| --- | --- | --- |
| openXfactory | Versioned profile schemas, contract validator, tracking and recovery decision tables with Node and Python interpreters, synthetic vectors, conformance driver with provider double, verifier and starter templates | The offline components need no listener, credentials or domain branches. The test driver and provider double communicate only inside the isolated test lane. |
| DomainXfactory | API host, application decisions, policy and fixture overlays, adapter enrollment, domain clients and tests | Owns workflows, data, approvals, consent, labels and evidence access. |
| Runtime or install owner | Storage, atomic leases, queue, transport, scoped identity, worker processes, readiness, backup and restore | Proves the selected deployment satisfies the profile under faults. |
| xFactory and managing owners | Compatible assembly pins and managed release decisions | A build, a handoff and a deployed readback have distinct evidence. |

### 2. Publish a small common interface with domain extensions

A versioned profile maps semantic operation roles to the domain's machine-readable API. For
HTTP, publish OpenAPI and positive and refusal examples. Each domain generates clients with
its own tooling. Map discovery, scoped resource listing, action eligibility, commands,
operation status and evidence retrieval. Preserve existing paths with explicit adapters. Use
stable operation identifiers and typed extensions for domain payloads. Define neutral outcome
classes and let each domain map its own error codes to them. Name the service that serves each
role, so approval, revocation and decision-record roles may be served by Hermes. A read-only
surface declares its bounded scope and refuses mutations. An operation with no mapping or no
proof stays unavailable. Every request a shipped first-party client issues resolves to a
mapped operation or a declared adapter.

Before a decision, verify client, actor, delegation or machine scope, tenant, subject, purpose
and current grants. Apply the intersection of all required authorities and deny when an
authority source is unavailable. Bind each approval to the canonical intent fingerprint and
observed revision. Filter before search, aggregation, expansion and caching. A capability
describes what may be requested at an observed revision. The service checks current authority
and preconditions before effects. A worker can propose follow-up work only through the
governed admission path. Existing human gates, credential brokerage and stronger domain rules
remain binding. Any conforming client may carry a separately authenticated human decision.
Bind the verified human, decision, canonical intent and current revision. Refuse machine and
delegated principals even on a channel marked human-present. Keep the decision parked on
silence or refusal.

A browser may use a trusted session adapter for sign-in, callbacks and request forgery
protection. Machines use dedicated identities and audience-bound grants. Each machine client
holds its own grant in the credential-contracts shape and never acts through a session another
client established. Tool interfaces inherit the authority of their own profile. For example,
[advisory MCP](../../specs/factory-mcp-conformance/spec.md) remains advisory. The execution
boundary is independent of the selected provider.

### 3. Reuse actual implementation components

| Common component | Inputs and observable results | Implementation owner outside the component |
| --- | --- | --- |
| Contract validator | Profile and operation schema to a validation and compatibility report | Domain generates clients with its own tooling and binds transport, identity and extensions. |
| Operation tracker tables | An accepted handle and observed events to the next permitted poll, retry, stop or reconcile decision. Published as data. | Client persists the key before sending and the handle on receipt, applies deadlines and performs I/O. |
| Worker recovery tables | Prior checkpoint, owner generation, command reference, provider guarantee and observed result to a permitted state transition or refusal. Published as data. | Host commits atomically, checks policy and ownership again at the effect boundary and performs provider I/O. |
| Conformance driver | Issues synthetic requests through the published API, injects the fault schedule, counts effects at its provider double and verifies evidence and records pass, fail or blocked results | Domain harness launches isolated services, wires the provider double and supplies its own safe fixtures. The driver verifies results independently of the harness. |

Release the decision tables, the two interpreters, the validator and the conformance driver as
separately identifiable artifacts under upstream governance. Pin source revision, artifact
digests, supported profile range and test vectors. Run one common set of vectors with both
interpreters. They share the tables and no other decision code. Implementations can replace an
interpreter only with demonstrated behavioral equivalence on the pinned vectors and on fault
schedules generated from a per-run seed. Deployment code belongs in the appropriate domain or
install repository. Creating a separate neutral product would require its own governed
placement under the [descendant rules](../../specs/domain-descendant-boundary/spec.md).

### 4. Give each effect one owner and preserve its history

Authenticate and normalize the request before accepting a stable key. Scope the key to tenant,
effective principal, operation and the canonical governed target after alias resolution. State
how tenant and target map to the job envelope’s installation, stack and layer scope. Bind a
canonical intent fingerprint including applicable subject, purpose, protected revision and
selection. Persist the operation, correlation, one provider reference and the recoverable
dispatch record atomically before acknowledging. Dispatch and reconciliation use that same
provider reference. An authorized equivalent replay returns the original handle. A changed
intent conflicts. A competing lease is a distinct busy outcome.

Fence ownership changes with a monotonically advancing generation. Resolve an uncertain
external result through the original provider identity. Checkpoint before sending and recheck
the lease and authorization after preparation at the effect boundary. Reconcile accepted
effects without a resend and restore domain state before settlement. A replacement may resend
only under durable deduplication covering the original identity and every outstanding attempt,
or after a confirmed provider fence followed by authoritative proof that no prior attempt was
accepted or can still take effect. Generation enforcement and a stale miss cannot prove
absence. Otherwise suspend the effect for disposition by the human role the domain names,
recorded as resolved by disposition and never as verified completion. Never infer success from
a timeout or assume exactly-once delivery. A definitive refusal before dispatch is terminal.
Keep unsettled keys recoverable across reloads and retention boundaries. Start terminal
retention at settlement. Use durable expiry evidence or verifiable key lifetimes to
distinguish an expired retry from a fresh submission. Refuse unprovable freshness.

After restoring a snapshot, keep admission, dispatch and schedules paused until a source
outside the rollback boundary establishes the generation high-water mark and every operation
in the gap. Fence above that mark, reconcile by the original reference even when no caller
returns and restore replay and expiry state. Keep affected work suspended if any proof is
missing.

Each schedule has a dedicated principal, accountable owner, deterministic occurrence key and
missed-run policy. Bound progress by scope so a blocked provider cannot stall independent
jobs. Verify readiness against observed progress and clear stale local failures on confirmed
peer settlement. Apply the same permit, denial, approval, revocation and revision cases to
each eligible transport. Require an active decision sink for commands. Record identity when
verified, resource, policy revision and correlation. An independent authorized reader can find
unresolved and recent work without a handle. Resolve credentials by reference for the job
only. Expose verified evidence and any required cleanup through opaque references. Check
entitlement again on each read. Domain stores retain sensitive details.

### 5. Version the upgrade and the way back

Declare supported client, API, worker, ingress or identity adapter, queue and storage
combinations along with the allowed identity profiles and rollback artifacts. Keep the actual
frozen predecessor in the compatibility record from the second release onward. Exclude
withdrawn digests from use. Verify an eligible alternative in both directions or block the
upgrade. For a first release prove there is no predecessor, rehearse return to the existing
deployment or safe withdrawal, and leave cross-version compatibility pending. Verify that
pending payloads survive reversal. Count ingress use for all callers, including unknown
callers. A gap resets the retirement window. Check both directions before switching. New
readers must understand pending work before writers change formats. Keep old readers viable
throughout the rollback window or block the upgrade. A UI rollback changes only the client
artifact and routing. On a registered managed subject, every switch and reversal crosses as
the governed handoff of the deployment handoff boundary, and an emergency reversal follows its
break-glass rule.

Use three distinct decisions under the [versioning
policy](../../../docs/contract-versioning-policy.md).

1. **Provisional pilot.** Land the opt-in profile outside the bundle after both interpreters
   pass. Keep the tagged release pin and all four checks unchanged. Verify a separate pilot
   commit and manifest covering every checker, table, interpreter, validator, vector and
   driver input before the fifth blocking check runs. Use an isolated target with an
   independently enrolled driver, unpredictable per-run values and a provider double. Refuse
   incomplete pins and local substitutes.
2. **Additive minor.** After all three reports, resolve pilot findings, repeat affected
   evidence against the final digest and verify release inventory, compatibility, changelog,
   digests, realized commit and annotated tag. An upgrading adopter replaces the provisional
   pin with the bundled profile and runs all five from one release checkout. Existing domains
   may retain their prior pin. No default or mandate follows automatically.
3. **Possible mandate.** Warn non-adopters for at least a full minor release. Require a
   separate ratification, breaking-change migration notes, current hold reviews and starter
   evidence before a mandatory major. A deferred mandate leaves the opt-in release available.

## Risks / Trade-offs

| Risk | Mitigation |
| --- | --- |
| Engineering-specific assumptions become mandatory | Prove the same vectors on a resource with no repository, project or clinical fields. |
| Shared client code becomes an authorization engine | Compare decisions with a direct, independently authenticated API client and deny revoked permissions server-side. |
| A process crashes after sending a request, or stalls before sending | Require original-identity deduplication or authoritative absence after provider fencing before resending. Otherwise suspend for disposition. Exercise stalled and stale owners and unavailable evidence. |
| A green test suite hides unsafe behavior | The conformance driver is the client, injects the faults, counts effects at its own provider double and runs a seeded-defect check. |
| A shared decision table carries one defect into every domain | Pin tables by digest, retain a verified non-withdrawn fallback and fail the gate on a withdrawn digest. |
| A quiet scheduled caller appears unused | Require complete observations for the longest applicable cadence, explicit owner evidence and a rollback rehearsal. |
| A central report leaks sensitive material | Keep raw proof local. Export bounded outcomes, counts and policy-approved references only. |
| Release pressure hides an untested domain | Publish separate readiness for the standard, each implementation, each environment and each client. |

## Phased migration plan

The phases below are acceptance decisions. The [handoff](tasks.md) assigns the upstream work
to one future Speckit feature. Downstream changes have their own owners and review. Each
adopter refreshes its source baseline before planning. Each pilot begins with an
owner-approved evidence scope and full inventory of callers, aliases, operations, authorities,
effects, versions and recovery owners. Require a fixture or named blocker for every route,
callback, schedule and unattended job.

| Phase | Owner and change | Evidence to advance | Hold or reverse |
| --- | --- | --- | --- |
| 1. Register review | openXfactory reviews DTN-027 against the three pinned source observations. | The register names the neutral boundary, owners and domain exclusions, and each observation is confirmed at its pinned commit. | Leave existing routing and ownership unchanged. |
| 2. Architecture | Brett Heap reviews the opt-in boundary, overlay model, component scope and three pilot plans for ratification. | Explicit decision on the exact packet with traceability to the existing gates, job and audit rules. | Revise the draft before building. |
| 3. Contracts and components | openXfactory specifies the profile, public role mappings, decision tables, interpreters and validator. | Closed examples, negative vectors and both interpreters reproducing every vector. | Withhold the candidate and retain the existing contract pin. |
| 4. Conformance | openXfactory runs isolated portability and fault tests, then lands the provisional profile on main outside the contract bundle through normal merge gates. | A conformant fixture passes. Deliberately coupled or unsafe variants, replayed observations and the seeded-defect run fail. Record the provisional commit and file digests. Bundle registration remains pending. | Reject incompatible artifacts. Preserve existing consumers and releases. |
| 5. codeXfactory | Engineering owners adopt the pinned profile on the existing headless implementation. | Independent read, write, restart, client replacement and unattended consumer evidence on the adopted build. | Reverse one family or client at a time with the journal intact. |
| 6. opsXfactory | Operations owners prove portability on the Python console, existing reports and background collectors. | API-only reports and tenant isolation agree before and after a console swap. | Restore the prior client or scoped report adapter and fence duplicate collectors. |
| 7. medXfactory | Medical owners prove authority and evidence preservation with the synthetic one-patient workflow. | Authorized readback, denial, revocation, custody and recovery pass without a UI. | Stop new admissions, preserve custody and revert the connector or client after reconciliation. |
| 8. Family adoption | openXfactory verifies the additive minor after the three pilots. A separate later decision governs compulsory adoption and starter defaults. xFactory records compatible pins separately. | The opt-in release has independent tag and compatibility evidence. Before a later mandate, a newly generated domain passes and a second scaffold preserves overlays. Every existing domain has a verified adoption or a migration hold that names an approver, reason, review date and exit condition. The domain owner requests a hold, Brett Heap approves it, and it is reviewed every 90 days and whenever a required edition is proposed. | Defer the mandatory release or retain affected domains on the prior compatible pin. |

### Phase 5 · codeXfactory

Start with the ratified `make-codexfactory-headless` scope. Map its API, application services,
worker leases, Dashboard and private consumers to the profile. Reuse existing tests as
evidence inputs. The QA Portfolio backend stays the single execution authority for governed QA
behind the API, which conforms to the profile as an application service. Keep
InkRouter-specific fixtures, provider selection and protected approvals local. The local gates
passed on `9b7b5a8b`. The review recorded in `f82ebefa` holds release on R1–R10. The pilot
cannot advance on that rehearsal alone.

1. Compare authorized and hidden directory, portfolio and release views with all UI assets
   absent. Repeat an edit through both transports on isolated data.
2. Stop the client during an isolated InkRouter operation, lose an acknowledgement, restart
   the worker and retrieve one verified receipt from an independent client.
3. Swap and restore only the Dashboard. Test scoped billing without browser startup. Keep the
   otherApp creating-browser qualification as separate browser evidence that a headless
   fixture cannot replace. Confirm each adapter owner before retirement. Existing local
   results cannot attest a new release.

4. Close all ten release blockers and recheck the remaining findings. Include ownership
   checked at the effect boundary, one canonical target per key, one provider reference for
   dispatch and lookup, terminal refusals, a required decision sink and a frozen prior
   artifact in the matrix. Also test tab reload after lost acknowledgement, restoration of
   channel state, progress in an unrelated scope during a stall and boot from staged
   components. Declare the provider guarantee for each adapter. Requalify the integrated head.

### Phase 6 · opsXfactory

Begin with read-only resource and report views. Preserve legacy `/api/dashboard/v1` and
`/api/config` consumers during transition. Separate the Python report services and API host
from the static console. Treat the public preview, the signed-in session, the local demo and
the report mount as different clients with different evidence. Issue a scoped machine identity
for the report API before testing API-only reports.

1. Compare one-client and multi-client access over synthetic reports. Check totals, exports,
   drill-down, unavailable sources and cached results for leakage.
2. Transfer one collector or reconciliation schedule with an explicit checkpoint. Kill the
   console and restart the worker. Verify a single observation and uninterrupted API access.
   Do not introduce infrastructure mutation rights.
3. Rehearse a console-only release and reversal while jobs continue. Keep enrolment review,
   environment restrictions and managed deployment authority intact. Preserve the previous
   adapter until scheduled consumers are confirmed.

### Phase 7 · medXfactory

Start with synthetic conformance inputs from the one-patient integration. Preserve the
separate patient, care organization and domain decisions. The proposed medXfactory scope is
synthetic only. Its owner must approve that scope. A fixture-only verdict can cover the
required edition within this scope alone, without clinical authority. Hosted, managed and
real-data status remain unverified. No other domain inherits that approval.

1. Map an authorized synthetic snapshot request, source provenance and custody receipt to
   neutral operation roles. Keep medical contents inside the domain.
2. Vary organization, subject, purpose, consent and reviewer state independently. Test
   revocation between admission and use, during assembly with partial outputs quarantined, and
   before a second reader requests evidence. Retry one request under the same key with a
   different purpose and require a conflict. A worker-detected opportunity cannot
   self-authorize a new workflow.
3. Interrupt assembly and replace the client. Reconcile the original snapshot identity and
   verify one custody history with no unauthorized disclosures. Hold any hosted or real-data
   use for a separate domain decision.

### Common transition and acceptance record

For every family, compare read-only results on equivalent fixtures before routing writes.
Pause new work, drain or reconcile outstanding effects, capture the high-water mark, fence the
prior owner and enable one replacement. Reverse that order under a new generation for
rollback. Never shadow a live write. Restore an adapter against the original history and retry
keys.

Each report identifies the domain, scope, tested revisions, supported tuple, fixture versions,
assertion counts, negative controls, remaining callers, holds and prior artifact. Label
offline, CI, hosted and managed readback separately. Retain only approved redacted evidence. A
fixture cannot satisfy required operating evidence. Inject faults only into isolated
job-scoped targets. Tear them down after the run. Keep managed observations read-only unless
the managing factory executes an accepted request. A release request cannot establish that the
release ran. Record any managing-side completion by its correlation reference.
