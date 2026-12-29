# DTN-027 revision request: headless API-first factories

Dec 20, 2026 · @Brett

## Summary

The draft change `standardize-headless-api-first-factories` should be returned as a revision request under tasks 1.3, not ratified as written. Option B (shared contracts and components, isolated deployments) is the right direction. The draft has wording gaps that undercut its main claims, and each gap is closed by a small text edit listed here.

**Draft reviewed.** `opensoft/openXfactory-private`, branch `wip/standardize-headless-api-first-factories`, commit `fb4122c`. Eight files: proposal, design, tasks and five spec deltas, with 14 requirements and 27 scenarios.

**What this request contains.**

- Five blockers (B1 to B5) and twelve major findings (M1 to M12) from the architecture review.
- Thirteen additions (N1 to N13) found after reading the linked base specs, the open changes that touch them and the codeXfactory headless release review.
- The wording that applies the decisions Brett made on 20 December 2026.

**How to read the edits.** Each section covers one file. “Replace” quotes the existing text and gives its replacement. “Add” gives new text and where it goes. Finding codes in brackets show why each edit exists.

No repository was changed in producing this request.

## Decisions recorded

Brett made twelve decisions on 20 December 2026, and every edit below applies them. He also confirmed that the Option A and Option C rows in edit D1 match the options he weighed.

| # | Decision | Applied in |
| --- | --- | --- |
| 1 | Human-only decisions work through any client with human-bound authentication. Machine and delegated identities are refused. | factory-api-first |
| 2 | Ratification covers the opt-in profile and the pilots only. The mandate is a later decision. Each hold names an approver, reason, review date and exit condition. | proposal, tasks, domain-conformance-checks |
| 3 | The conformance check runs as an active black-box client with an upstream provider double and its own fault injection. | design, domain-conformance-checks |
| 4 | Tracking and recovery decisions ship as decision tables plus vectors. The SDK generator is deferred. | proposal, design, tasks, factory-runtime-components, register |
| 5 | The profile is provisional until the three pilots report. It lands on main outside the contract bundle, the pilots pin it by commit and digest, and it joins a bundle as an additive minor when they report. | proposal, design, tasks, factory-runtime-components |
| 6 | A human role the domain names disposes of uncertain effects. The outcome is “resolved by disposition”, never verified completion. | design, factory-headless-execution |
| 7 | The codeXfactory Portfolio sole-caller rule and the creating-browser qualification both conform as written. Neither needs an exception. | design Phase 5, tasks |
| 8 | medXfactory’s synthetic evidence satisfies the required edition, labelled fixture-only, with hosted and real-data status unverified. | domain-conformance-checks, tasks |
| 9 | Each domain’s full inventory is entry evidence for its own pilot. Phase 1 is the register review only. | design, tasks |
| 10 | A replacement worker resends only when the provider deduplicates on the original identity or enforces the owner generation. Otherwise the work is suspended. | design, factory-headless-execution |
| 11 | openXfactory writes both the Node and the Python interpreter for the decision tables. The two-language gate stays before the provisional profile lands. | proposal, design, tasks, factory-runtime-components |
| 12 | The domain owner requests a migration hold, Brett approves it, and it is reviewed every 90 days and whenever a required edition is proposed. | design Phase 8 |

**Why decision 7 needs no exception.** The ratified codeXfactory change `make-codexfactory-headless` makes the QA Portfolio backend the single execution authority behind the API for governed QA. That is an application service, which the neutral profile already requires. The same design keeps the otherApp creating-browser qualification as a separate end-to-end check that a headless fixture cannot replace. That is browser evidence, not an exception to headless operation.

**Why decision 5 keeps the profile out of the bundle.** The contract versioning policy allows only additions and deprecations inside a major version. Any narrowing of a released shape is breaking and needs a new major after a full minor of warnings. A profile inside the bundle could therefore not be tightened from pilot findings.

## Source observation check

All three source observations in the DTN-027 register entry hold at their pinned commits. The codeXfactory one is accurate but was overtaken the same day by a release review that holds the rehearsal.

| Domain | Pinned commit | Cited lines | Result |
| --- | --- | --- | --- |
| codeXfactory | `87fbfb0`, 20 Dec 2026 01:11 UTC | `specs/350-headless-factory/plan.md` 9–11 and 69–74; `tasks.md` 222–225, 244–249, 284–287 | Confirmed. The lines show shared application services, a client swap during a run, an eight-combination replacement matrix and explicit limits on hosted claims. |
| opsXfactory | `bdc8563`, 18 Dec 2026 | `deploy/console/server.py` 130–148; `specs/053-cross-client-views/spec.md` 11–15 | Confirmed. One Python handler serves report routes, `/api/config` and static assets. The spec’s central test is one-of-two-clients isolation. |
| medXfactory | `1ec3776`, 14 Nov 2026 | `README.md` 38–57; `docs/omnigent-trigger-boundary.md` 15–21 | Confirmed. Patient, care organization and domain authority are separate scopes, and Omnigent may only propose a trigger. |

**Later evidence that changes readiness.** codeXfactory branch `350-headless-factory` at `f82ebef` (20 Dec 2026 17:53 UTC) records 1,831 package tests and 8,076 repository tests passing with zero skips. Its independent review still lists ten release blockers, R1 to R10. They include a paused worker that sent once after its last lease check, one intent producing three operations through route aliases, and dispatch and lookup using different provider references. The release is held.

**What the observations add to the pilots.**

- **opsXfactory.** At the pinned commit the report routes take the caller’s session from a cookie. An independent API client needs a non-browser identity before “API-only reports” can be tested. The console runs in four modes: public preview, signed-in session, local demo and report mount.
- **medXfactory.** The observation covers authority documents only. No headless implementation evidence exists yet, so Phase 7 is entirely prospective. The one-patient integration it starts from exists as `specs/005-one-patient-integration-conformance`.
- **codeXfactory.** The review findings are concrete cases of what the neutral profile must make normative. They are mapped to edits N1 to N4, B3, M2 and M5 below.

## Finding codes

Each edit below cites the finding it closes.

| Code | Finding | Severity |
| --- | --- | --- |
| B1 | Human decisions have no path when every UI is offline | Blocker |
| B2 | Conformance can be self-attested by the domain harness | Blocker |
| B3 | A stalled owner can still send after a takeover | Blocker |
| B4 | What ratification commits to is ambiguous | Blocker |
| B5 | The ratification record cannot reference a complete packet | Blocker |
| M1 | The intent fingerprint omits subject and purpose | Major |
| M2 | In-flight work cannot be found without the handle | Major |
| M3 | Transport parity is tested on one refusal only | Major |
| M4 | “Supported client action” is self-declared | Major |
| M5 | The combination matrix can be vacuous | Major |
| M6 | Uncertain work has no terminal path | Major |
| M7 | Schedules lack a principal, an occurrence identity and a missed-run policy | Major |
| M8 | Key expiry admits duplicates | Major |
| M9 | Restore from backup is unaddressed | Major |
| M10 | Design-only invariants are not normative | Major |
| M11 | “Independent” bindings are undefined and the profile is released before any pilot | Major |
| M12 | Phase 1 and task 1.1 disagree on inventory depth | Major |
| N1 | The key is reserved before aliases are resolved (codeXfactory R3) | Major |
| N2 | Dispatch and lookup can use different provider references (codeXfactory R5) | Major |
| N3 | A definitive refusal can be revived by a later grant (codeXfactory R2) | Major |
| N4 | A missing decision sink drops decisions silently (codeXfactory R9) | Major |
| N5 | The headless check blocks the gate without being a pack member, which the base conformance spec forbids | Major |
| N6 | Approvals are not bound to the intent fingerprint; `workflow-gate-contract` covers gate shape only | Major |
| N7 | The key scope is not mapped to the job envelope’s installation, stack and layer scope | Minor |

Six more codes come from the overlap check against the deployment handoff boundary, credential contracts, the contract versioning policy, the runtime services plan and the open change to MCP conformance.

| Code | Finding | Severity |
| --- | --- | --- |
| N8 | “Client” means calling software in these specs, while the layer vocabulary reserves `client` as the legacy name of the tenant layer | Minor |
| N9 | The required edition is a breaking change, so the policy requires a full minor release of warnings before it | Major |
| N10 | The profile needs neutral outcome classes with per-domain code mappings, as the ratified MCP auth-profile change already rules | Major |
| N11 | Switches, reversals and fault runs on a registered managed subject must go through the deployment handoff boundary | Major |
| N12 | Machine-client grants, session reuse and credential material in checkpoints are not tied to credential contracts | Major |
| N13 | The role mapping does not name which service serves approval, revocation and decision records, which the runtime services plan gives to Hermes | Minor |

## Edits to proposal.md

Seven replacements. They narrow what ratification commits to, restate the deliverables and correct the readiness claim.

**P1 · Why · \[B4\].** Replace

> These are migration candidates. Each domain still owns its adoption decision.

with

> These are migration candidates. Each domain still owns its adoption decision. This change ratifies the additive opt-in profile and the pilot plan only. Required enforcement is a separate later decision.

**P2 · Why · \[readiness\].** Replace

> The codeXfactory rehearsal gives us a working example.

with

> The codeXfactory rehearsal gives us a working example that passes its local gates and remains held for release by its own independent review.

**P3 · What Changes, bullet 1 · \[B1\].** Replace

> Keep human decisions bound to the authorized human.

with

> Keep human decisions bound to the authorized human and available through any conforming client that presents human-bound authentication.

**P4 · What Changes, bullet 3 · \[decisions 3, 4, 11\].** Replace

> Deliver reusable client generation, operation tracking and worker recovery components with a pinned conformance suite. Allow alternative implementations that pass the same behavior tests.

with

> Deliver versioned decision tables for operation tracking and worker recovery, Node and Python interpreters that share only those tables, a contract validator and a pinned conformance suite that acts as an independent client. Client SDK generation is deferred. Allow alternative implementations that pass the same behavior tests.

**P5 · What Changes, bullet 5 · \[B4, decision 5\].** Replace

> Introduce the profile through a compatible adoption path. Make it the default for new factories and a required target for every existing factory through governed upgrades. Old pins continue to describe their original obligations.

with

> Introduce the profile as an additive opt-in profile that lands on main outside the contract bundle and stays provisional until the three pilots report. It joins a bundle as an additive minor when they report. A later, separately ratified decision may make it the default for new factories and a required target for existing factories through governed upgrades. Old pins continue to describe their original obligations.

**P6 · Modified Capabilities · \[N5\].** Replace

> adds a pinned headless profile check with a staged adoption rule.

with

> adds a pinned headless profile check as a conditional member of the conformance pack, with a staged adoption rule.

**P7 · Impact · \[decisions 3, 4\].** Replace

> openXfactory owns the specifications, contract release, offline reference components, starter integration and verifier.

with

> openXfactory owns the specifications, contract release, decision tables and interpreters, conformance driver and provider double, starter integration and verifier.

## Edits to design.md

One new section, 30 sentence replacements, three table changes and one added step. The design must carry every rule the specs make normative, because the Speckit feature traces to both.

### D1 · Add “Options considered” before “Decisions” · \[B5\]

The packet names Option B and never describes A or C. Add this section. The A and C rows are reconstructed from the two sentences in Decision 1, and Brett confirmed they match the options he weighed.

| Option | Shape | Outcome |
| --- | --- | --- |
| A. Standards only | openXfactory publishes requirements and tests. Each domain writes its own tracking, retry and recovery logic. | Not chosen. Recovery behavior diverges and each domain repeats the same defects. |
| B. Shared contracts and components, isolated deployments | openXfactory ships schemas, decision tables, interpreters and a conformance suite. Each domain runs its own API, workers and stores. | Chosen. |
| C. Central platform | One hosted service runs admission, tracking and recovery for every domain. | Not chosen. It couples upgrades, outages and data custody across domains. |

### Sentence replacements

| Edit | Existing text | Replacement |
| --- | --- | --- |
| D2 · §1 owner table, openXfactory deliverable · \[decisions 3, 4, 11\] | Versioned profile schemas, SDK generator and source bindings, pure operation tracking and recovery libraries, synthetic vectors, verifier and starter templates | Versioned profile schemas, contract validator, tracking and recovery decision tables with Node and Python interpreters, synthetic vectors, conformance driver with provider double, verifier and starter templates |
| D3 · §1 owner table, openXfactory boundary · \[B2\] | Offline and deterministic. No listener, scheduler daemon, secrets or domain branches. | Deterministic. No external network, listener, scheduler daemon, secrets or domain branches. The conformance driver acts as a loopback client. |
| D4 · §2 · \[decision 4\] | For HTTP, publish OpenAPI, generated bindings and positive and refusal examples. | For HTTP, publish OpenAPI and positive and refusal examples. Each domain generates clients with its own tooling. |
| D5 · §2 · \[M4\] | An operation with no mapping or no proof stays unavailable. | An operation with no mapping or no proof stays unavailable. Every request a shipped first-party client issues resolves to a mapped operation or a declared adapter. |
| D6 · §2 · \[M10, N6\] | Apply the intersection of all required authorities. | Apply the intersection of all required authorities and deny when an authority source is unavailable. Bind each approval to the canonical intent fingerprint and observed revision. |
| D7 · §2 · \[B1\] | Existing human gates, credential brokerage and stronger domain rules remain binding. | Existing human gates, credential brokerage and stronger domain rules remain binding. A human-only decision is recordable through any conforming client with human-bound authentication, under the parked-decision rules of the roles and authority model. |
| D8 · §3 · \[decisions 4, 11\] | Release the reusable libraries and generated bindings as separately identifiable artifacts under upstream governance. | Release the decision tables, the two interpreters, the validator and the conformance driver as separately identifiable artifacts under upstream governance. |
| D9 · §3 · \[M11\] | Run one common set of vectors with Node and Python bindings. | Run one common set of vectors with both interpreters. They share the tables and no other decision code. |
| D10 · §3 · \[B2\] | Implementations can replace a library only with demonstrated behavioral equivalence. | Implementations can replace an interpreter only with demonstrated behavioral equivalence on the pinned vectors and on fault schedules generated from a per-run seed. |
| D11 · §4 · \[N1, N7\] | Scope the key to tenant, effective principal, operation and governed target. | Scope the key to tenant, effective principal, operation and the canonical governed target after alias resolution. State how tenant and target map to the job envelope’s installation, stack and layer scope. |
| D12 · §4 · \[M1\] | Bind a canonical intent fingerprint including the protected revision and selection. | Bind a canonical intent fingerprint including applicable subject, purpose, protected revision and selection. |
| D13 · §4 · \[N2\] | Persist the operation, correlation and recoverable dispatch record atomically before acknowledging. | Persist the operation, correlation, one provider reference and the recoverable dispatch record atomically before acknowledging. Dispatch and reconciliation use that same provider reference. |
| D14 · §4 · \[B3, M6\] | Without authoritative reconciliation or provider deduplication, suspend the effect for review. | A replacement resends only when the provider deduplicates on that identity or enforces the generation. A lookup that finds nothing is not enough, because a stalled owner may still send. Otherwise suspend the effect for disposition by the human role the domain names, recorded as resolved by disposition and never as verified completion. |
| D15 · §4 · \[N3, M8, M9\] | Never infer success from a timeout or assume exactly-once delivery. | Never infer success from a timeout or assume exactly-once delivery. A definitive refusal before dispatch is terminal. A retry after key retention receives a distinct expired outcome. After a restore to an earlier store state, advance the generation past any issued value and reconcile the gap before admitting work. |
| D16 · §5 · \[M5\] | Declare supported client, API, worker, queue and storage combinations along with the allowed identity profiles and rollback artifacts. | Declare supported client, API, worker, ingress or identity adapter, queue and storage combinations along with the allowed identity profiles and rollback artifacts. The supported set includes the immediately preceding release of each component as a frozen artifact. |
| D17 · §5 · \[decision 5\] | Propose an additive opt-in profile first. | Propose an additive opt-in profile first. It stays provisional until the three pilots report: it lands on main outside the contract bundle, the pilots pin it by commit and digest, and it may be revised from their findings. It joins a bundle as an additive minor when they report. |
| D18 · Phase 3 owner cell · \[decision 4\] | openXfactory specifies the profile, public role mappings and independently consumable libraries. | openXfactory specifies the profile, public role mappings, decision tables, interpreters and validator. |
| D19 · Phase 3 evidence cell · \[decision 11\] | Closed examples, negative vectors and reproducible bindings for two languages. | Closed examples, negative vectors and both interpreters reproducing every vector. |
| D20 · Phase 4 owner cell · \[decision 5\] | openXfactory runs isolated portability and fault tests, then publishes an additive release through normal release gates. | openXfactory runs isolated portability and fault tests, then lands the provisional profile on main outside the contract bundle through normal merge gates. |
| D21 · Phase 4 evidence cell · \[B2\] | A conformant fixture passes and deliberately coupled or unsafe variants fail. | A conformant fixture passes. Deliberately coupled or unsafe variants, replayed observations and the seeded-defect run fail. |
| D22 · Phased plan intro · \[decision 9, M12\] | Each adopter refreshes its source baseline before planning. | Each adopter refreshes its source baseline before planning. Each pilot opens with that domain’s full inventory: every known route, callback, schedule and unattended job has a fixture or a named blocker. |
| D23 · Phase 8 evidence cell · \[B4\] | Every existing domain has a verified adoption or a visible migration hold. | Every existing domain has a verified adoption or a migration hold that names an approver, reason, review date and exit condition. The domain owner requests a hold, Brett Heap approves it, and it is reviewed every 90 days and whenever a required edition is proposed. |
| D24 · Phase 5 detail · \[decision 7 revised\] | Reuse existing tests as evidence inputs and keep the Portfolio backend as the sole caller of governed QA operations. | Reuse existing tests as evidence inputs. The QA Portfolio backend stays the single execution authority for governed QA behind the API, which conforms to the profile as an application service. |
| D25 · Phase 5 step 3 · \[decision 7 revised\] | Test scoped billing without browser startup separately from the creating-browser obligation. | Test scoped billing without browser startup. Keep the otherApp creating-browser qualification as separate browser evidence that a headless fixture cannot replace. |
| D26 · Phase 6 detail · \[M4, source check\] | Treat the sample preview and the signed-in portal as different clients with different evidence. | Treat the public preview, the signed-in session, the local demo and the report mount as different clients with different evidence. Issue a scoped machine identity for the report API before testing API-only reports. |
| D27 · Phase 7 step 2 · \[M1\] | Test revocation between admission and use and before a second reader requests evidence. | Test revocation between admission and use, during assembly with partial outputs quarantined, and before a second reader requests evidence. Retry one request under the same key with a different purpose and require a conflict. |

### D28 · §3 component table: replace all four rows · \[B2, B3, M2, decisions 3, 4\]

| Common component | Deterministic input and output | Implementation owner outside the component |
| --- | --- | --- |
| Contract validator | Profile and operation schema to a validation and compatibility report | Domain generates clients with its own tooling and binds transport, identity and extensions. |
| Operation tracker tables | An accepted handle and observed events to the next permitted poll, retry, stop or reconcile decision. Published as data. | Client persists the key before sending and the handle on receipt, applies deadlines and performs I/O. |
| Worker recovery tables | Prior checkpoint, owner generation, command reference, provider guarantee and observed result to a permitted state transition or refusal. Published as data. | Host commits atomically, checks policy and ownership again at the effect boundary and performs provider I/O. |
| Conformance driver | Issues synthetic requests through the published API, injects the fault schedule, counts effects at its provider double and reads evidence back, to machine-readable pass, fail or blocked results | Domain harness launches isolated services, wires the provider double and supplies its own safe fixtures. It reports no observations of its own. |

### D29 · Risks table · \[B2, B3\]

Replace the row “A process crashes after sending a request” with the first row below, and add the other two.

| Risk | Mitigation |
| --- | --- |
| A process crashes after sending a request, or stalls before sending | Resend only under provider deduplication or generation enforcement. Otherwise suspend for disposition. Exercise stalled and stale owners and unavailable evidence. |
| A green test suite hides unsafe behavior | The conformance driver is the client, injects the faults, counts effects at its own provider double and runs a seeded-defect check. |
| A shared decision table carries one defect into every domain | Pin tables by digest, keep the prior table selectable and fail the gate on a withdrawn digest. |

### D30 · Phase 1 row: replace · \[M12, decision 9\]

| Phase | Owner and change | Evidence to advance | Hold or reverse |
| --- | --- | --- | --- |
| 1. Register review | openXfactory reviews DTN-027 against the three pinned source observations. | The register names the neutral boundary, owners and domain exclusions, and each observation is confirmed at its pinned commit. | Leave existing routing and ownership unchanged. |

### D31 · Phase 5: add step 4 after step 3 · \[B3, M5, N1 to N4\]

> 4. Close the codeXfactory release review findings that the profile makes normative: ownership checked at the effect boundary, one canonical target per key, one provider reference for dispatch and lookup, terminal refusals, a required decision sink and a frozen prior artifact in the matrix. Declare the provider guarantee for each adapter. Requalify the integrated head.

### Replacements added by the overlap check

| Edit | Existing text | Replacement |
| --- | --- | --- |
| D32 · §2 · \[N10, N13\] | Use stable operation identifiers and typed extensions for domain payloads. | Use stable operation identifiers and typed extensions for domain payloads. Define neutral outcome classes and let each domain map its own error codes to them. Name the service that serves each role, so approval, revocation and decision-record roles may be served by Hermes. |
| D33 · §2 · \[N12\] | Machines use dedicated identities and audience-bound grants. | Machines use dedicated identities and audience-bound grants. Each machine client holds its own grant in the credential-contracts shape and never acts through a session another client established. |
| D34 · §5 · \[N11\] | A UI rollback changes only the client artifact and routing. | A UI rollback changes only the client artifact and routing. On a registered managed subject, every switch and reversal crosses as the governed handoff of the deployment handoff boundary, and an emergency reversal follows its break-glass rule. |
| D35 · §5 · \[N9\] | The first release making the profile compulsory for previously conforming domains follows the breaking-change process with migration notes. | The first release making the profile compulsory for previously conforming domains follows the breaking-change process with migration notes. At least one full minor release before it warns every domain that has not declared the profile. |

## Edits to tasks.md

Eleven replacements. They keep the review, handoff and evidence gates in step with the revised specs.

| Edit | Existing text | Replacement |
| --- | --- | --- |
| T1 · 1.1 · \[B5\] | Review DTN-027 against the three pinned source observations and verify the register identifies the neutral boundary, owners and domain exclusions. | Review DTN-027 against the three pinned source observations, confirm each at its pinned commit and record any later evidence that changes readiness. Verify the register identifies the neutral boundary, owners and domain exclusions. |
| T2 · 1.2 · \[N5, B1\] | Review all five deltas against existing job, workflow, authority, credential, release and conformance requirements. | Review all five deltas against existing job, workflow, authority, credential, release and conformance requirements, including conformance pack membership and parked-decision delivery. |
| T3 · 1.3 · \[B4, B5\] | Verify that the decision names the component scope and phased adoption policy before implementation. | Verify that the decision names the component scope and phased adoption policy, states that it covers the opt-in profile and the pilots only, and lists the revision or digest of every referenced document before implementation. |
| T4 · 2.2 · \[decisions 4, 11\] | Require the feature to demonstrate reusable client generation, tracking and recovery components on neutral fixtures. Verify reproducible artifacts, two independent language bindings and identical required outcomes. | Require the feature to demonstrate the contract validator and the tracking and recovery decision tables on neutral fixtures. Verify reproducible artifacts, Node and Python interpreters that share only the tables, and identical required outcomes. |
| T5 · 2.3 · \[B4\] | Check prior-pin behavior, opt-in failures, required-edition enforcement and a second scaffold run that preserves local overlays. | Check prior-pin behavior, opt-in failures, required-edition enforcement, a migration hold with a missing approver or review date, and a second scaffold run that preserves local overlays. |
| T6 · 2.4 · \[B2, B3, M8, M9, N1\] | Review fault and reversal evidence for UI removal, disconnection, identity revocation, uncertain effects, stale ownership, peer incompatibility, quiet consumers and restoration with original history. Verify missing or skipped required checks cannot pass. | Review fault and reversal evidence for UI removal, disconnection, identity revocation, uncertain effects, stale ownership, a stalled owner resuming after takeover, alias retries, expired keys, store restore, peer incompatibility, quiet consumers and restoration with original history. Verify that the driver issued every request itself, that replayed observations and the seeded-defect run fail, and that missing or skipped required checks cannot pass. |
| T7 · 3.1 · \[decision 5\] | Verify the additive release inventory, compatibility statement, matching changelog, realized commit, digests and annotated tag under the contract release policy. Record the verified release identity. | Verify the provisional profile’s realized commit and file digests on main and its absence from the contract bundle manifest. Record the verified identity. Registration in a bundle under the contract release policy follows the pilots. |
| T8 · 3.2 · \[decisions 7, 9, 10\] | Issue the codeXfactory pilot brief with Portfolio ownership, independent InkRouter receipts, scoped billing and separate browser evidence. Verify the brief names the adapter retirement hold and rollback test. | Issue the codeXfactory pilot brief with its full inventory, Portfolio ownership, independent InkRouter receipts, scoped billing, separate browser evidence and closure of its release review findings. Verify the brief names the provider guarantee for each adapter, the adapter retirement hold and the rollback test. |
| T9 · 3.3 · \[decision 9, M4\] | Issue the opsXfactory pilot brief with Python portability, report isolation, single-owner collection and independent console rollback. Verify it distinguishes sample and signed-in evidence. | Issue the opsXfactory pilot brief with its full inventory, Python portability, a scoped machine identity for the report API, report isolation, single-owner collection and independent console rollback. Verify it distinguishes public preview, signed-in, local demo and report-mount evidence. |
| T10 · 3.4 · \[decisions 8, 9, M1\] | Issue the medXfactory pilot brief with synthetic inputs, separate authorities, revocation and custody checks. Verify it excludes real data and clinical execution authority. | Issue the medXfactory pilot brief with its full inventory, synthetic inputs, separate authorities, purpose-bound keys, revocation and custody checks. Verify it excludes real data and clinical execution authority and labels its evidence fixture-only. |
| T11 · 3.5 · \[decision 5\] | Record the follow-on decision for mandatory enforcement, starter activation and compatible assembly pins. | Open the follow-on decision for mandatory enforcement, starter activation, compatible assembly pins and registration of the profile in a contract bundle. |

## Edits to specs/factory-api-first

Two replacements, six additions to capability text and ten new scenarios. The capability goes from 6 scenarios to 16.

### Requirement: Published operations are the factory interface

**A1 · Add to the end of the requirement text · \[M4\].**

> Every request a shipped first-party client issues MUST resolve to a mapped operation or a declared compatibility adapter, and each such operation MUST be invocable by an independent client holding equivalent authority. Discovery SHALL state the supported contract versions.

**A2 · Add scenario · \[M4\].**

```markdown
#### Scenario: A first-party client uses an unmapped route

- **WHEN** requests recorded from a shipped UI on isolated fixtures include a route with no mapped operation or declared adapter
- **THEN** the conformance check fails and names the route
- **AND** every mapped operation that the UI used succeeds from the conformance driver's own identity with equivalent authority
```

### Requirement: Application services own decisions and state changes

| Edit | Existing text | Replacement |
| --- | --- | --- |
| A3 · \[M10\] | Each decision MUST apply the current client grant, effective actor, tenant, target, applicable subject, purpose, revision and required approvals before acting. | Each decision MUST apply the intersection of the current client grant, effective actor, tenant, target, applicable subject, purpose, revision and required approvals before acting. An unavailable authority source MUST result in denial. |
| A4 · \[N4\] | Each attempted command SHALL produce a redacted, correlated decision record. | Each attempted command SHALL produce a redacted, correlated decision record naming the verified identity where available, the resource and the policy revision. A command MUST fail when no decision sink is in effect. |

**A5 · Add to the end of the requirement text · \[M3, N6, N3, M10\].**

> For each published operation, every supported transport, schedule and adapter MUST yield identical outcomes across the profile’s decision vector: permit, deny, missing approval, revoked grant and stale revision. An approval SHALL be bound to the canonical intent fingerprint and observed revision and MUST NOT satisfy a different intent. A definitive refusal before dispatch SHALL be terminal, and a later grant MUST NOT revive it. A worker or tool profile SHALL propose follow-up work only through governed admission, and an advisory tool profile MUST NOT submit a command.

**A6 · Add six scenarios · \[M3, M10, N3, N4, N6\].**

```markdown
#### Scenario: Two transports diverge on a decision

- **WHEN** the conformance driver submits each case of the decision vector for one operation through every supported transport, schedule and adapter
- **THEN** every path returns the same outcome for the same case
- **AND** any divergence fails the check and names the operation, path and case

#### Scenario: An authority source is unavailable

- **WHEN** a consent, grant or approval source cannot be reached while a decision is evaluated
- **THEN** the service denies the request and records the unavailable source
- **AND** no effect is dispatched from a cached or earlier answer

#### Scenario: A refused request meets a later grant

- **WHEN** a command is definitively refused before dispatch and the missing grant is issued afterwards
- **THEN** the refused operation stays terminal and produces no effect
- **AND** only a new authorized submission can start the work

#### Scenario: No decision sink is in effect

- **WHEN** a command is attempted while the decision record sink is absent or failing
- **THEN** the command fails without an effect
- **AND** readiness reports the affected operations as unavailable

#### Scenario: An approval is reused for a different intent

- **WHEN** a request presents an approval bound to another fingerprint or a superseded revision
- **THEN** the service refuses it and the original approval remains intact

#### Scenario: A worker originates work outside admission

- **WHEN** a worker or an advisory tool profile attempts to start a command without governed admission
- **THEN** the service refuses the attempt and records it
- **AND** a proposal submitted through admission is decided like any other request
```

### Requirement: Separate identities and filter before disclosure

**A7 · Add to the end of the requirement text · \[B1\].**

> A human-only decision SHALL be recordable through any conforming client that presents the domain’s trusted human-bound authentication and MUST NOT depend on a specific first-party UI. A delegated or machine client MUST NOT satisfy it unless the domain’s gate contract declares that channel human-present. A parked decision SHALL follow the delivery rules of `roles-authority-model`, under which silence stays blocked.

**A8 · Add scenario · \[B1\].**

```markdown
#### Scenario: A human decides with every UI offline

- **WHEN** all UI assets are absent and an operation awaits a human-only decision
- **THEN** a replacement client presenting human-bound authentication records the decision and the operation proceeds
- **AND** the same request under a machine or delegated identity is refused and the operation stays parked
```

### Additions from the overlap check

**A9 · Add to the end of the Purpose section · \[N8\].**

> In this capability and its three sibling capabilities, client means calling software: a UI, a CLI, automation or a tool adapter. It never names the legacy `client` layer, which the layer vocabulary calls tenant.

**A10 · Add to the end of “Published operations are the factory interface” · \[N10\].**

> The profile SHALL define neutral outcome classes. Each domain SHALL map its own error codes to them in its published contract, and the profile SHALL NOT require a neutral error-code vocabulary.

**A11 · Add to the end of “Separate identities and filter before disclosure” · \[N12\].**

> Each machine client SHALL hold its own grant in the `credential-contracts` shape, with issuer, approver, expiry and audit reference, and MUST NOT act through a session another client established.

**A12 · Add two scenarios, the first under “Published operations”, the second under “Separate identities” · \[N10, N12\].**

```markdown
#### Scenario: Two domains use different codes for one outcome

- **WHEN** two domains report an idempotency conflict under different error codes
- **THEN** the conformance driver recognizes both through each domain's declared outcome mapping
- **AND** neither domain is required to rename a published code

#### Scenario: A client reuses another client's session

- **WHEN** a machine client presents a session or token that another client established
- **THEN** the service refuses the request
- **AND** the first client's access is unaffected
```

## Edits to specs/factory-headless-execution

Four replacements, five additions to requirement text and eleven new scenarios. The capability goes from 6 scenarios to 17.

### Requirement: Factory operation survives complete UI removal

| Edit | Existing text | Replacement |
| --- | --- | --- |
| H1 · scenario “Every UI is offline during a scheduled operation” · \[first start\] | **WHEN** the service starts without UI assets and an enrolled schedule becomes due | **WHEN** the service starts without UI assets on a store that no interactive client has touched and an enrolled schedule becomes due |

**H2 · Add to the end of the requirement text · \[M7\].**

> Each schedule SHALL run under a dedicated machine principal with a named accountable owner, admit each occurrence through durable admission under a deterministic occurrence key and declare its missed-occurrence policy.

**H3 · Add two scenarios · \[M7\].**

```markdown
#### Scenario: The scheduler restarts at the due time

- **WHEN** the scheduler stops and restarts while an occurrence is due
- **THEN** that occurrence is admitted once under its deterministic key and produces one effect
- **AND** occurrences missed during a longer outage follow the schedule's declared missed-occurrence policy

#### Scenario: Unavailable work is not reported healthy

- **WHEN** a schedule's accountable owner is revoked or a required worker is absent
- **THEN** readiness reports the affected operations as blocked or unavailable
- **AND** unaffected operations continue to report healthy
```

### Requirement: Durable admission and stable replay

| Edit | Existing text | Replacement |
| --- | --- | --- |
| H4 · \[M1, N1\] | A durable command MUST bind a stable key to a tenant, effective principal, operation, governed target and canonical intent. | A durable command MUST bind a stable key to a tenant, effective principal, operation, the canonical governed target after alias resolution and canonical intent, including applicable subject, purpose, protected revision and selection. |
| H5 · \[N2\] | Before acknowledging acceptance the factory SHALL atomically persist an operation identity, original correlation and recoverable dispatch obligation. | Before acknowledging acceptance the factory SHALL atomically persist an operation identity, original correlation, one provider reference used for both dispatch and reconciliation, and a recoverable dispatch obligation. |

**H6 · Add to the end of the requirement text · \[M8, M9\].**

> A retry presented after its key’s retention MUST receive a distinct expired outcome and MUST NOT be admitted as new. After restoring an earlier store state the factory MUST advance the owner generation beyond any previously issued value and reconcile effects in the gap by original identity before admitting new work.

**H7 · Add four scenarios · \[N1, M1, M8, M9\].**

```markdown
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
```

### Requirement: Exclusive recovery of uncertain work

| Edit | Existing text | Replacement |
| --- | --- | --- |
| H8 · \[B3\] | If a provider may have accepted an effect, the replacement MUST reconcile it by original identity or use proven provider deduplication. It MUST suspend unverifiable work for disposition before any repeat that could duplicate the effect. | An owner MUST checkpoint each attempt under its generation before sending and MUST verify ownership at the final effect boundary. If a prior owner may have sent or may still send an effect, the replacement MUST reconcile it by original identity. It MAY resend only when the provider is proven to deduplicate on the original operation identity or to enforce the owner generation. A lookup that finds no effect MUST NOT by itself authorize a resend. All other work MUST be suspended for disposition. |

**H9 · Add to the end of the requirement text · \[M6\].**

> Disposition SHALL be a human-only decision by a role the domain names, recorded against the operation. It SHALL yield a distinct outcome, resolved by disposition, that MUST NOT be reported as verified completion.

**H10 · Add two scenarios · \[B3, M6\].**

```markdown
#### Scenario: A stalled owner resumes after takeover

- **WHEN** the owner stalls between its ownership check and the provider send, a replacement takes responsibility and the first owner then resumes
- **THEN** the provider records one effect where it deduplicates on the original identity or enforces the generation
- **AND** for any other provider the replacement sends nothing and the operation is suspended for disposition

#### Scenario: A human disposes of unprovable work

- **WHEN** a suspended operation's outcome cannot be established and the domain-named role records a disposition
- **THEN** the operation ends as resolved by disposition with that decision on its record
- **AND** it is never reported as verified completion and a machine attempt to dispose of it is refused
```

### Requirement: Independent verified evidence

**H11 · Add to the end of the requirement text · \[M2\].**

> An authorized reader SHALL be able to list unresolved and recent operations for its permitted scope and target without holding an operation identity.

**H12 · Add two scenarios · \[M2, evidence withholding\].**

```markdown
#### Scenario: A client lost its handle

- **WHEN** a client fails before saving its key or operation identity and a fresh authorized client lists unresolved operations for the target
- **THEN** the pending operation appears with its original identity
- **AND** the list contains only operations the reader is entitled to see

#### Scenario: The reader's authority is withdrawn

- **WHEN** a reader who retrieved evidence loses the applicable grant, consent or approval
- **THEN** later reads of that evidence are refused
- **AND** the refusal is indistinguishable from the one given for a nonexistent operation
```

### Addition from the overlap check

**H13 · Add to the end of “Exclusive recovery of uncertain work” · \[N12\].**

> Provider credentials SHALL reach the worker by reference in ephemeral job scope under `credential-contracts`. Checkpoints, dispatch records and evidence MUST NOT contain credential material.

**H14 · Add scenario under the same requirement · \[N12\].**

```markdown
#### Scenario: A worker fails while holding a credential

- **WHEN** a worker that fetched a provider credential crashes and a replacement takes over
- **THEN** the replacement fetches the credential under its own identity
- **AND** no credential material is found in the checkpoint, dispatch record or evidence
```

## Edits to specs/factory-client-independence

Two replacements, three additions to requirement text and four new scenarios. The capability goes from 6 scenarios to 10. The requirement “Isolated clients and trusted entry points” is unchanged.

### Requirement: Test every supported combination in both directions

| Edit | Existing text | Replacement |
| --- | --- | --- |
| C1 · \[M5\] | Each domain SHALL list supported versions and immutable identities for the client, API, worker, queue format and store format. | Each domain SHALL list supported versions and immutable identities for the client, API, worker, ingress or identity adapter, queue format and store format. The supported set MUST include the immediately preceding release of each independently releasable component as a frozen artifact, never a rebuild. |

**C2 · Add to the end of the requirement text · \[M5\].**

> Work admitted by the newer version MUST remain processable after reversal.

**C3 · Add two scenarios · \[M5\].**

```markdown
#### Scenario: A domain declares a single combination

- **WHEN** a domain's supported set omits the immediately preceding release of an independently releasable component, or supplies it as a rebuild
- **THEN** the conformance check fails and names the component

#### Scenario: Work admitted by a newer worker survives reversal

- **WHEN** an operation is admitted under the candidate worker and the worker is then reversed to the preceding release
- **THEN** the preceding worker completes or safely reconciles the operation under its original identity
- **AND** a format the preceding release cannot read blocks the upgrade before any traffic moves
```

### Requirement: Evidence before compatibility retirement

| Edit | Existing text | Replacement |
| --- | --- | --- |
| C4 · \[unknown callers\] | complete redacted usage observations with zero remaining calls over an agreed window covering the longest cadence | complete redacted usage observations, measured at the ingress for every caller including unidentified ones, with zero remaining calls over an agreed window covering the longest cadence |

**C5 · Add to the end of the requirement text.**

> A gap in observation SHALL restart the window.

**C6 · Add scenario.**

```markdown
#### Scenario: Usage observation has a gap

- **WHEN** observation at the ingress was unavailable for part of the agreed window
- **THEN** the window restarts from the end of the gap and the adapter stays supported
```

### Addition from the overlap check

**C7 · Add to the end of “Test every supported combination in both directions” · \[N11\].**

> On a registered managed subject, a switch or reversal SHALL cross as the governed handoff of `deployment-handoff-boundary`. The domain’s authority SHALL end at the artifacts, their digests and the compatibility evidence.

**C8 · Add scenario under the same requirement · \[N11\].**

```markdown
#### Scenario: A reversal targets a managed surface

- **WHEN** a client, API or worker reversal targets a registered managed subject
- **THEN** the domain supplies the prior artifact digest and compatibility evidence, and the managing factory executes the change under an accepted request
- **AND** an emergency reversal outside that path is followed by a retroactive request within the policy window
```

## Edits to specs/factory-runtime-components

Two replacements, two additions to requirement text and two new scenarios. The capability goes from 4 scenarios to 6.

### Requirement: Reusable and independently consumable components

| Edit | Existing text | Replacement |
| --- | --- | --- |
| R1 · \[decisions 4, 11\] | openXfactory SHALL provide versioned offline reference components for contract validation and client generation, operation tracking and worker recovery decisions. | openXfactory SHALL provide versioned offline reference components for contract validation, operation tracking and worker recovery decisions. Tracking and recovery decisions SHALL be published as versioned decision tables with interpreters in at least two languages. Client generation is outside this profile edition. |

**R2 · Add to the end of the requirement text · \[shared defect\].**

> A release record SHALL be able to mark a component withdrawn, and a domain gate MUST fail on a withdrawn digest.

**R3 · Add scenario.**

```markdown
#### Scenario: A component digest is withdrawn

- **WHEN** the release record marks a component digest withdrawn and a domain still pins it
- **THEN** the domain gate fails and names the withdrawn component
- **AND** the previous compatible component remains selectable
```

### Requirement: Language-independent conformance and domain overlays

| Edit | Existing text | Replacement |
| --- | --- | --- |
| R4 · \[M11, decision 5\] | At least two independent language bindings MUST pass the same vectors before the first profile release. | At least two interpreters that share only the published decision tables MUST pass the same vectors before the first profile release. Until the three pilots report, the profile SHALL be provisional: it lands outside the contract bundle, adopters pin it by commit and file digest, and it MAY be revised from pilot findings. Its registration in a contract bundle SHALL end provisional status. |

**R5 · Add to the end of the requirement text · \[B2\].**

> Equivalence SHALL be shown on the pinned vectors and on fault schedules generated from a per-run seed that the result records.

**R6 · Add scenario · \[B2\].**

```markdown
#### Scenario: An implementation matches only the pinned vectors

- **WHEN** a candidate reproduces every pinned vector and diverges on a fault schedule generated from the run's seed
- **THEN** the verifier refuses the substitution and records the seed
```

## Edits to specs/domain-conformance-checks

One new MODIFIED requirement, three replacements, three additions to requirement text and six new scenarios. The delta goes from 5 scenarios to 11.

### K1 · Add a MODIFIED Requirements section · \[N5\]

The base spec says pack membership is the only thing that makes a check blocking, and it names four scripts. The delta makes the headless check fail the gate without joining the pack. Add the section below. OpenSpec needs the base requirement restated in full, so copy its text and scenarios unchanged from `openspec/specs/domain-conformance-checks/spec.md`, then append the paragraph and scenario shown.

```markdown
## MODIFIED Requirements

### Requirement: The conformance-check pack is openxFactory-owned and runs from the pinned checkout

[base requirement text and its four scenarios, unchanged]

A domain that declares the headless profile SHALL add the canonical headless architecture check as a fifth pack member, and membership SHALL confer blocking status on it under the same rule. Unlike the other members, this check runs against an isolated running target that the domain harness launches. A domain that has not declared the profile SHALL run the four-member pack unchanged.

#### Scenario: A declaring domain's pack includes the headless check

- **WHEN** a domain whose reviewed declaration selects the headless profile runs its gate
- **THEN** the headless check runs as a pack member from the pinned checkout and a nonzero exit fails the gate
- **AND** a domain without the declaration runs the four existing members only
```

### Requirement: Pinned headless profile and adoption gate

| Edit | Existing text | Replacement |
| --- | --- | --- |
| K2 · requirement text · \[B2\] | The check MUST cover the published interface, component isolation, execution behavior, supported upgrades and legacy obligations. | The check MUST cover the published interface, component isolation, execution behavior, supported upgrades and legacy obligations. The check SHALL act as the independent client. It issues requests only through the published API under identities obtained through the domain’s declared enrollment path, injects the fault schedule itself, uses per-run unpredictable values that must reappear in effects and evidence, and counts effects at an upstream-supplied provider double. Domain-reported observations alone MUST NOT satisfy a required case. The check SHALL include a seeded-defect run that a valid target must fail. |
| K3 · scenario “An existing factory cannot yet upgrade” · \[B4\] | **THEN** the family inventory shows the domain owner, outstanding obligations and migration hold | **THEN** the family inventory shows the domain owner, outstanding obligations and a migration hold naming its approver, reason, review date and exit condition |
| K4 · scenario “A required edition becomes the new domain baseline” · \[tasks 2.3\] | **AND** deleting or disabling the profile fails validation on that edition | **AND** deleting or disabling the profile fails validation on that edition, and a second starter run preserves local overlays |

**K5 · Add to the end of the requirement text · \[B4\].**

> A migration hold SHALL name an approver, reason, review date and exit condition.

**K6 · Add three scenarios · \[B2, B4\].**

```markdown
#### Scenario: Observations are replayed instead of executed

- **WHEN** a target returns recorded observations, or the run's unpredictable values do not reappear in effects and evidence
- **THEN** the check fails the affected cases and conformance is withheld

#### Scenario: The seeded defect goes undetected

- **WHEN** the check enables its seeded double-effect defect and the run still passes
- **THEN** the run is reported invalid and cannot satisfy the gate

#### Scenario: A required edition is proposed before the pilots report

- **WHEN** a required edition is proposed without recorded outcomes for all three pilots, without a preceding full minor release of warnings, or with a hold that lacks an approver, reason, review date or exit condition
- **THEN** the release gate refuses the edition
```

### Requirement: Evidence is scoped to the tested surface

**K7 · Add to the end of the requirement text · \[decision 8\].**

> Fixture-only evidence MAY satisfy the required edition and MUST be labelled fixture-only.

**K8 · Add scenario · \[decision 8\].**

```markdown
#### Scenario: A domain adopts on synthetic fixtures only

- **WHEN** a domain's adoption evidence consists of synthetic fixtures with no hosted run
- **THEN** the result can satisfy the required edition and is labelled fixture-only
- **AND** hosted, managed and real-data status are shown as unverified
```

### Addition from the overlap check

**K9 · Add to the end of “Pinned headless profile and adoption gate” · \[N9, N11\].**

> Before a required edition, at least one full minor release SHALL warn every domain that has not declared the profile. The fault schedule SHALL run only against an isolated target in the domain’s own execution lane that is torn down with the job. A check against a registered managed subject SHALL be read-only unless the managing factory executes it under an accepted request.

**K10 · Add scenario under the same requirement · \[N11\].**

```markdown
#### Scenario: A fault run is pointed at a managed surface

- **WHEN** the check is asked to inject faults into a target that resolves to a registered managed subject
- **THEN** the check refuses to run its fault schedule there
- **AND** read-only readback against that target is labelled hosted or managed evidence
```

## Edits to the DTN-027 register entry

Four replacements and one added paragraph in `docs/domain-neutralization-candidate-register.md`. They bring the entry in line with decisions 4 and 11 and with the current codeXfactory evidence.

| Edit | Existing text | Replacement |
| --- | --- | --- |
| G1 · Candidate list row · \[decisions 3, 4\] | Versioned profiles, reusable offline components, starter templates and pinned conformance tests | Versioned profiles, decision tables with two interpreters, starter templates and a pinned conformance driver |
| G2 · Decision and priority · \[readiness\] | Implementation readiness scores 2/3 because only the engineering pilot has demonstrated the replacement exercise in these observations. | Implementation readiness scores 2/3 because only the engineering pilot has demonstrated the replacement exercise in these observations. That pilot passes its local gates and is held for release by its own independent review (codeXfactory `f82ebef`, ten blocking findings). |
| G3 · Decision and priority · \[M11\] | Domain leakage risk scores 1/3 if all normative examples use synthetic, opaque references and two independent bindings. | Domain leakage risk scores 1/3 if all normative examples use synthetic, opaque references and two interpreters that share only the published decision tables. |
| G4 · Upstream artifacts · \[decisions 3, 4, 11\] | Govern API roles, independent operation and release, versioned client and recovery components, a pinned verification profile and a starter with synthetic fixtures. Include compatibility and retirement tests. | Govern API roles, independent operation and release, versioned tracking and recovery decision tables with two interpreters, a contract validator, a pinned verification profile whose driver acts as an independent client, and a starter with synthetic fixtures. Client generation stays with each domain. Include compatibility and retirement tests. |

**G5 · Add after “Domain exclusions” · \[tasks 1.1\].** Task 1.1 asks that the register identify owners. The entry says only “with their owners”.

> **Owners.** openXfactory owns the profile, decision tables, interpreters, validator and conformance driver. codeXfactory, opsXfactory and medXfactory each own their adoption decision, API host, application decisions, data and evidence.

## Still open

Every decision is made and the edits are ready for the Codex session in WSL to apply. With every edit applied the packet holds 15 requirements (14 added, 1 modified) and 60 scenarios.

### Steps to apply

- [ ] Apply the edits to the draft on `wip/standardize-headless-api-first-factories` in `opensoft/openXfactory-private`.
- [ ] Run `openspec validate --strict` and the repository gates on the revised text.
- [ ] Record the revision request under task 1.3. After the edits land and validate, record ratification with the revision or digest of every referenced document.

### Checks not done

- **Overlap check coverage.** Read in full: `credential-contracts`, `deployment-handoff-boundary`, and the runtime services plan. Read with long lines cut short: `domain-conformance-checks`, `workflow-gate-contract` and the open MCP auth-profile delta. Read in part: `factory-mcp-conformance`, `roles-authority-model` and the layer vocabulary.
- **Contract versioning policy.** Read in full: Version Identity, Release Digest Inventory, Bundle Realization Order, Supported-Domain Regression Denominator, Change Classes, Domain Upgrade Runbook and Compatibility Direction. The historical release records and the deprecation register were not read.
- **Open credential changes.** `add-credential-escrow-checkout`, `add-per-tenant-app-manifest-provisioning` and `add-requirement-ref-resolution-integrity` were read by requirement heading, plus the modified dispatch-credential rule. Nothing read conflicts with this change.
- **Strict validation.** `openspec validate --strict` was not run on the revised text.
- **codeXfactory review.** The first few hundred characters of each finding R1 to R18 were read, not the full report.

### What wording cannot establish

| Evidence level | What it covers | Who supplies it |
| --- | --- | --- |
| Wording, once these edits land | Authority boundaries, fail-closed rules, key binding, the resend rule, evidence scoping, retirement preconditions | This change |
| Upstream implementation | Both interpreters reproducing every vector, the driver rejecting replayed observations and the seeded defect, the gate failing on skipped cases, starter behavior | The one Speckit feature |
| Per-domain hosted or managed runs | Store atomicity and lease fencing on real storage, the provider guarantee of each adapter starting with InkRouter, revocation latency, ingress routing with the UI removed, usage observations for retirement, managed rollback, backup and restore | Each domain and its runtime owner |

### Left out on purpose

Three optional improvements are not written as edits: a tombstone period for retired routes, client enrollment that does not depend on a UI, and isolation between scopes so one blocked provider cannot stall unrelated work (codeXfactory R7).
