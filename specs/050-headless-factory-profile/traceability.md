# Requirements and scenario coverage

Status: draft
Kind: acceptance map

The [owner decision](../../openspec/changes/standardize-headless-api-first-factories/review/ratification.md)
covers the original 15 requirements and 78 written scenarios. The working deltas repair one
section boundary. The [quickstart](quickstart.md) checks the parsed bodies and task references.
The following rows allocate tests. A planned row carries no test result.

The first task in each row owns the acceptance node. The node is the named test module in
that task’s `verify` field followed by `::test_scenario[ID]`. For example, A01 is
`tests/headless_profile/test_bindings.py::test_scenario[A01]`. Expand each case over its
required callers, tuples, authority states and environments. Verify exact expected identities
and assertion counts inside the case. Other listed tasks supply complementary behavior.
Use the full linked WHEN, THEN and AND clauses as the oracle. Require positive and negative
controls even when the title mentions only one. Retain the IDs across edits.

## Requirements and scenarios

### FR-001 · Published operations are the factory interface

[factory-api-first](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| A01 | [A new client discovers a bounded action](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-a-new-client-discovers-a-bounded-action) | FR-001 | T013, T027 |
| A02 | [A provider stops responding](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-a-provider-stops-responding) | FR-001 | T013, T027 |
| A03 | [A first-party client uses an unmapped route](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-a-first-party-client-uses-an-unmapped-route) | FR-001 | T013, T027 |
| A04 | [Two domains use different codes for one outcome](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-two-domains-use-different-codes-for-one-outcome) | FR-001 | T013, T027 |

### FR-002 · Application services own decisions and state changes

[factory-api-first](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| A05 | [A second transport retries a stale edit](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-a-second-transport-retries-a-stale-edit) | FR-002 | T014, T027 |
| A06 | [Authority expires while work is pending](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-authority-expires-while-work-is-pending) | FR-002 | T014, T027 |
| A07 | [Two transports diverge on a decision](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-two-transports-diverge-on-a-decision) | FR-002 | T014, T027 |
| A08 | [An authority source is unavailable](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-an-authority-source-is-unavailable) | FR-002 | T014, T027 |
| A09 | [A refused request meets a later grant](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-a-refused-request-meets-a-later-grant) | FR-002 | T014, T027 |
| A10 | [No decision sink is in effect](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-no-decision-sink-is-in-effect) | FR-002 | T014, T027, T031 |
| A11 | [An approval is reused for a different intent](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-an-approval-is-reused-for-a-different-intent) | FR-002 | T014, T027 |
| A12 | [A worker originates work outside admission](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-a-worker-originates-work-outside-admission) | FR-002 | T014, T027 |

### FR-003 · Separate identities and filter before disclosure

[factory-api-first](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| A13 | [A machine attempts a human decision](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-a-machine-attempts-a-human-decision) | FR-003 | T015, T027 |
| A14 | [One tenant has two subjects with different audiences](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-one-tenant-has-two-subjects-with-different-audiences) | FR-003 | T015, T027 |
| A15 | [A human decides with every UI offline](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-a-human-decides-with-every-ui-offline) | FR-003 | T015, T027 |
| A16 | [A client reuses another client's session](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-a-client-reuses-another-clients-session) | FR-003 | T015, T027 |
| A17 | [A trusted channel lacks a human decision](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-api-first/spec.md#scenario-a-trusted-channel-lacks-a-human-decision) | FR-003 | T015, T027 |

### FR-004 · Factory operation survives complete UI removal

[factory-headless-execution](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| H01 | [Every UI is offline during a scheduled operation](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-every-ui-is-offline-during-a-scheduled-operation) | FR-004 | T028 |
| H02 | [The scheduler restarts at the due time](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-the-scheduler-restarts-at-the-due-time) | FR-004 | T028 |
| H03 | [Unavailable work is not reported healthy](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-unavailable-work-is-not-reported-healthy) | FR-004 | T028 |
| H04 | [An unrelated provider stalls](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-an-unrelated-provider-stalls) | FR-004 | T028 |
| H05 | [A peer completes a failed claim](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-a-peer-completes-a-failed-claim) | FR-004 | T028 |

### FR-005 · Durable admission and stable replay

[factory-headless-execution](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| H06 | [An acknowledgement is lost](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-an-acknowledgement-is-lost) | FR-005 | T029, T016 |
| H07 | [A key is reused with changed intent](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-a-key-is-reused-with-changed-intent) | FR-005 | T029 |
| H08 | [One intent arrives through several aliases](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-one-intent-arrives-through-several-aliases) | FR-005 | T029 |
| H09 | [A key is reused with a different purpose](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-a-key-is-reused-with-a-different-purpose) | FR-005 | T029 |
| H10 | [A retry arrives after key retention](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-a-retry-arrives-after-key-retention) | FR-005 | T029, T016 |
| H11 | [The store is restored to an earlier state](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-the-store-is-restored-to-an-earlier-state) | FR-005 | T031 |
| H12 | [A reply is lost across a reload and retention boundary](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-a-reply-is-lost-across-a-reload-and-retention-boundary) | FR-005 | T029, T016 |
| H13 | [An accepted effect is missing from a restored store](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-an-accepted-effect-is-missing-from-a-restored-store) | FR-005 | T031 |

### FR-006 · Exclusive recovery of uncertain work

[factory-headless-execution](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| H14 | [A worker fails after external acceptance](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-a-worker-fails-after-external-acceptance) | FR-006 | T030, T017 |
| H15 | [The provider cannot prove the outcome](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-the-provider-cannot-prove-the-outcome) | FR-006 | T030, T017 |
| H16 | [A stalled owner resumes after takeover](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-a-stalled-owner-resumes-after-takeover) | FR-006 | T030, T017 |
| H17 | [A human disposes of unprovable work](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-a-human-disposes-of-unprovable-work) | FR-006 | T032, T017 |
| H18 | [A worker fails while holding a credential](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-a-worker-fails-while-holding-a-credential) | FR-006 | T030, T017 |
| H19 | [A provider accepts before takeover but the acknowledgement is lost](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-a-provider-accepts-before-takeover-but-the-acknowledgement-is-lost) | FR-006 | T030, T017 |
| H20 | [An earlier request reaches the provider during takeover](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-an-earlier-request-reaches-the-provider-during-takeover) | FR-006 | T030, T017 |
| H21 | [Ownership changes during policy evaluation](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-ownership-changes-during-policy-evaluation) | FR-006 | T030, T017 |

### FR-007 · Independent verified evidence

[factory-headless-execution](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| H22 | [A second client reads after the first disconnects](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-a-second-client-reads-after-the-first-disconnects) | FR-007 | T032, T015 |
| H23 | [A client lost its handle](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-a-client-lost-its-handle) | FR-007 | T032, T016 |
| H24 | [The reader's authority is withdrawn](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-headless-execution/spec.md#scenario-the-readers-authority-is-withdrawn) | FR-007 | T032, T015 |

### FR-008 · Isolated clients and trusted entry points

[factory-client-independence](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| C01 | [A UI attempts to invoke a provider](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md#scenario-a-ui-attempts-to-invoke-a-provider) | FR-008 | T033 |
| C02 | [A private callback reaches an unavailable client](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md#scenario-a-private-callback-reaches-an-unavailable-client) | FR-008 | T033 |

### FR-009 · Test every supported combination in both directions

[factory-client-independence](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| C03 | [Replace and restore a UI during an active operation](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md#scenario-replace-and-restore-a-ui-during-an-active-operation) | FR-009 | T034, T033 |
| C04 | [Upgrade a backend with the client held fixed](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md#scenario-upgrade-a-backend-with-the-client-held-fixed) | FR-009 | T034 |
| C05 | [A domain declares a single combination](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md#scenario-a-domain-declares-a-single-combination) | FR-009 | T034 |
| C06 | [Work admitted by a newer worker survives reversal](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md#scenario-work-admitted-by-a-newer-worker-survives-reversal) | FR-009 | T034 |
| C07 | [A reversal targets a managed surface](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md#scenario-a-reversal-targets-a-managed-surface) | FR-009 | T034 |
| C08 | [A component is released independently for the first time](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md#scenario-a-component-is-released-independently-for-the-first-time) | FR-009 | T034 |
| C09 | [The predecessor has been withdrawn](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md#scenario-the-predecessor-has-been-withdrawn) | FR-009 | T034 |

### FR-010 · Evidence before compatibility retirement

[factory-client-independence](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| C10 | [A periodic client has been quiet](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md#scenario-a-periodic-client-has-been-quiet) | FR-010 | T035 |
| C11 | [Restore a disabled fixture adapter](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md#scenario-restore-a-disabled-fixture-adapter) | FR-010 | T035 |
| C12 | [Usage observation has a gap](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-client-independence/spec.md#scenario-usage-observation-has-a-gap) | FR-010 | T035 |

### FR-011 · Reusable and independently consumable components

[factory-runtime-components](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-runtime-components/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| R01 | [A domain consumes only the operation tracker](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-runtime-components/spec.md#scenario-a-domain-consumes-only-the-operation-tracker) | FR-011 | T022, T016 |
| R02 | [A shared component changes behavior](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-runtime-components/spec.md#scenario-a-shared-component-changes-behavior) | FR-011 | T021, T020 |
| R03 | [A component digest is withdrawn](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-runtime-components/spec.md#scenario-a-component-digest-is-withdrawn) | FR-011 | T021, T037 |

### FR-012 · Language-independent conformance and domain overlays

[factory-runtime-components](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-runtime-components/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| R04 | [Two implementations use different resource models](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-runtime-components/spec.md#scenario-two-implementations-use-different-resource-models) | FR-012 | T020, T040 |
| R05 | [An overlay weakens a refusal](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-runtime-components/spec.md#scenario-an-overlay-weakens-a-refusal) | FR-012 | T020, T022 |
| R06 | [An implementation matches only the pinned vectors](../../openspec/changes/standardize-headless-api-first-factories/specs/factory-runtime-components/spec.md#scenario-an-implementation-matches-only-the-pinned-vectors) | FR-012 | T020, T040 |

### FR-013 · Pinned headless profile and adoption gate

[domain-conformance-checks](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| K01 | [An existing domain opts into the additive profile](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-an-existing-domain-opts-into-the-additive-profile) | FR-013 | T038, T037 |
| K02 | [A required edition becomes the new domain baseline](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-required-edition-becomes-the-new-domain-baseline) | FR-013 | T061, T039 |
| K03 | [An existing factory cannot yet upgrade](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-an-existing-factory-cannot-yet-upgrade) | FR-013 | T060, T067 |
| K04 | [Observations are replayed instead of executed](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-observations-are-replayed-instead-of-executed) | FR-013 | T026, T040 |
| K05 | [The seeded defect goes undetected](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-the-seeded-defect-goes-undetected) | FR-013 | T026, T040 |
| K06 | [A required edition is proposed before the pilots report](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-required-edition-is-proposed-before-the-pilots-report) | FR-013 | T059, T060, T061 |
| K07 | [A fault run is pointed at a managed surface](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-fault-run-is-pointed-at-a-managed-surface) | FR-013 | T026 |
| K08 | [A pilot has an older released contract](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-pilot-has-an-older-released-contract) | FR-013 | T037, T038 |
| K09 | [The profile joins an additive minor while enforcement is deferred](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-the-profile-joins-an-additive-minor-while-enforcement-is-deferred) | FR-013 | T059, T066 |
| K10 | [A hold is populated but lacks valid authorization or timely review](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-hold-is-populated-but-lacks-valid-authorization-or-timely-review) | FR-013 | T060 |

### FR-014 · Evidence is scoped to the tested surface

[domain-conformance-checks](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md) · Added

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| K11 | [A passing local run has no hosted confirmation](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-passing-local-run-has-no-hosted-confirmation) | FR-014 | T036 |
| K12 | [A known caller has no applicable evidence](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-known-caller-has-no-applicable-evidence) | FR-014 | T036 |
| K13 | [A domain adopts on synthetic fixtures only](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-domain-adopts-on-synthetic-fixtures-only) | FR-014 | T036, T057 |
| K14 | [A synthetic result cannot replace required operating evidence](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-synthetic-result-cannot-replace-required-operating-evidence) | FR-014 | T036, T057 |

### FR-015 · The conformance-check pack is openxFactory-owned and runs from the pinned checkout

[domain-conformance-checks](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md) · Modified

| ID | Ratified scenario | Requirement | Tasks |
| --- | --- | --- | --- |
| K15 | [A domain repo invokes the pack from its pinned checkout](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-domain-repo-invokes-the-pack-from-its-pinned-checkout) | FR-015 | T038 |
| K16 | [A copied check is a conformance defect](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-copied-check-is-a-conformance-defect) | FR-015 | T038 |
| K17 | [The pin-check overlap is a declared non-goal](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-the-pin-check-overlap-is-a-declared-non-goal) | FR-015 | T038 |
| K18 | [A roster nonconformance fails the gate rather than reporting](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-roster-nonconformance-fails-the-gate-rather-than-reporting) | FR-015 | T038 |
| K19 | [A declaring domain's pack includes the headless check](../../openspec/changes/standardize-headless-api-first-factories/specs/domain-conformance-checks/spec.md#scenario-a-declaring-domains-pack-includes-the-headless-check) | FR-015 | T038 |

## Additional handoff obligations

| Requirement | Acceptance | Tasks |
| --- | --- | --- |
| FR-016 | Frozen register, scope and approval, owner entry inventories | T001, T002, T003, T004, T044, T049, T054, T068 |
| FR-017 | Engineering brief, controls and integrated outcome | T044, T045, T046, T047, T048, T062 |
| FR-018 | Operations brief, controls and scoped outcome | T049, T050, T051, T052, T053, T062 |
| FR-019 | Medical brief, controls and synthetic outcome | T054, T055, T056, T057, T058, T062 |
| FR-020 | Publication, reversal, adoption and deferral | T059, T060, T061, T062, T063, T064, T065, T066, T067, T068 |

## Success criteria

| Criterion | Task coverage |
| --- | --- |
| SC-001 | T001, T002, T003, T004, T041, T068 |
| SC-002 | T010, T016, T017, T018, T019, T020, T021, T022, T023, T040, T041, T062 |
| SC-003 | T005, T006, T011, T012, T013, T014, T015, T022, T026, T027, T040, T050, T055 |
| SC-004 | T007, T015, T016, T017, T023, T025, T028, T029, T030, T031, T032, T040, T045, T051, T056 |
| SC-005 | T009, T024, T025, T026, T027, T028, T033, T036, T040, T041, T042, T047, T052, T057, T059 |
| SC-006 | T004, T009, T036, T044, T045, T046, T047, T048, T049, T050, T052, T053, T054, T055, T057, T058, T059, T062, T068 |
| SC-007 | T008, T033, T034, T035, T046, T048, T051, T053, T056, T058, T063, T064, T065, T066 |
| SC-008 | T010, T037, T038, T039, T041, T042, T043, T060, T061, T062, T063, T064, T065, T066, T067, T068 |
