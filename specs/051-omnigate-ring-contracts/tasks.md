# Tasks for Omnigate Rings shared contracts

Status: draft
Kind: implementation tasks
Branch: `051-omnigate-ring-contracts`
Date: 2026-12-23

Use the [plan](plan.md), [requirements](spec.md), [data model](data-model.md),
[decision interface](contracts/decisions.md), [conformance interface](contracts/conformance.md)
and [traceability matrix](traceability.md). Each task covers a contract,
authority boundary or qualification decision and carries the governed `[O]`
tier. Run commands at the worktree root. Keep all examples synthetic.

Before implementation resolve critical Spec Kit analysis findings, disposition
other findings and record the owner and steward walkthrough required by the
[handoff](../../openspec/changes/add-omnigate-rings/tasks.md). Confirm #1386
has landed before integrating the feature.

Write the listed test first. Show the missing behavior or an intentionally
wrong result fails, then make it pass. Fixture tasks test the paired inputs
and reviewed expected differences independently of the future evaluator.
Every family includes its owner and trace ID. Every implementation task checks
the allowed result, a refusal and the unchanged state outside its scope.

## Phase 1 · Setup

Establish the approved baseline and a deterministic way to read examples.

**Independent check** — Change a source scenario ID or remove an expected owner in a temporary copy. The check must name the missing obligation.

- [X] T001 [P] [O] Map each of the 12 requirements, 36 scenario IDs and X01 through X04 to owners in a coverage manifest. Detect gaps, duplicated assignments and divergence from the ratified deltas (FR-018, SC-002). — files: `scripts/omnigate_rings/data/coverage.json`, `tests/omnigate_rings/test_coverage.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_coverage.py`
- [X] T002 [P] [O] Create a fixture builder with synthetic IDs, deterministic UTC time, explicit offset transitions and isolated state per variant. Reject external reads, wall clock dependence and leaked state (FR-018, SC-006). — files: `tests/omnigate_rings/fixtures.py`, `tests/omnigate_rings/test_fixtures.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_fixtures.py`

T001 and T002 can proceed together. Both precede the shared interfaces.

## Phase 2 · Shared records and replay

Make all later decisions use the same closed vocabulary and retry rules.

**Independent check** — Replay one authorized mutation twice, then change the actor, version and request body independently. Only the first call changes state.

- [X] T003 [O] Define shared record, request, decision and receipt schemas with explicit kinds, candidate versions, scoped IDs, exact integers, validity bounds, known operations and closed reasons. Reject extra fields and unknown versions (FR-017, X01). — files: `scripts/omnigate_rings/data/schemas/common.json`, `scripts/omnigate_rings/data/schemas/request.json`, `scripts/omnigate_rings/data/schemas/decision.json`, `scripts/omnigate_rings/data/schemas/receipt.json`, `tests/omnigate_rings/test_common.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_common.py`
- [X] T004 [P] [O] Load closed schemas and trusted local references. Catch duplicate keys, unresolved references, units outside bounds and unsupported kinds before any effect (FR-017, X01). — files: `scripts/omnigate_rings/loader.py`, `tests/omnigate_rings/test_loader.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_loader.py`
- [X] T005 [P] [O] Implement receipt lookup with authorization before disclosure, canonical payload and revision comparison, scoped operation IDs and atomic replay. Prove changed callers cannot see past outcomes and conflicting reuse fails (FR-017, X02). — files: `scripts/omnigate_rings/replay.py`, `scripts/omnigate_rings/data/cases/X02/`, `tests/omnigate_rings/test_replay.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_replay.py`
- [X] T006 [O] Build ordered event evaluation with explicit authority context, half-open expiries, deterministic refusal precedence and atomic state transitions. Verify missing handlers, expired parents and stale revisions leave state unchanged (FR-017, FR-018). — files: `scripts/omnigate_rings/decisions.py`, `scripts/omnigate_rings/state.py`, `tests/omnigate_rings/test_decisions.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_decisions.py`

Complete T003 first. T004 and T005 can proceed together against the common record definitions. T006 joins their outputs.

## Phase 3 · US1 · Join as an individual (P1)

Demonstrate personal signup and owner-controlled setup with no automatic rights.

**Independent check** — A personal account can verify without an employer. Grant installation alone, restart with consent withdrawn and qualify only one of two profiles. Expect zero ordinary jobs.

- [X] T007 [P] [US1] [O] Author P01–P03 and I01–I04 pairs for personal registration, linked invitation, incomplete proof, authorized Microsoft handoff, credential-bearing package and unavailable routes. Assert zero implicit rights (FR-001, FR-002, SC-001). — files: `scripts/omnigate_rings/data/cases/P01/`, `scripts/omnigate_rings/data/cases/P02/`, `scripts/omnigate_rings/data/cases/P03/`, `scripts/omnigate_rings/data/cases/I01/`, `scripts/omnigate_rings/data/cases/I02/`, `scripts/omnigate_rings/data/cases/I03/`, `scripts/omnigate_rings/data/cases/I04/`, `tests/omnigate_rings/test_signup_cases.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_signup_cases.py`
- [X] T008 [P] [US1] [O] Author P04–P08 pairs for install-only approval, wrong owner, unsigned or incompatible update, resume after withdrawal and one failed qualification among two rings. Record expected setup states (FR-003, FR-004, SC-004). — files: `scripts/omnigate_rings/data/cases/P04/`, `scripts/omnigate_rings/data/cases/P05/`, `scripts/omnigate_rings/data/cases/P06/`, `scripts/omnigate_rings/data/cases/P07/`, `scripts/omnigate_rings/data/cases/P08/`, `tests/omnigate_rings/test_setup_cases.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_setup_cases.py`
- [X] T009 [P] [US1] [O] Define participant proof, link and discovery decisions. Require control of both identities. Deny email-only linking and exclude private rings, rosters and queues from public summaries (FR-001, SC-001). — files: `scripts/omnigate_rings/data/schemas/participant.json`, `scripts/omnigate_rings/participation.py`, `tests/omnigate_rings/test_participation.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_participation.py`
- [X] T010 [P] [US1] [O] Define installation, route and consent records. Require signed compatible releases, exact owner scope and independent managed policy. Refuse hidden route changes, reusable credentials and widened approval (FR-002, FR-003, SC-001). — files: `scripts/omnigate_rings/data/schemas/installation.json`, `scripts/omnigate_rings/data/schemas/consent.json`, `scripts/omnigate_rings/intake.py`, `tests/omnigate_rings/test_intake.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_intake.py`
- [X] T011 [US1] [O] Evaluate setup checkpoints, dedicated WSL 2 and Ubuntu evidence for Linux profiles, restart reauthorization, preserved distributions and harmless per-ring tests. Invalidate changed evidence, distinguish absent and failed tests and register US1 operations (FR-004, SC-004, SC-005). — files: `scripts/omnigate_rings/data/schemas/qualification.json`, `scripts/omnigate_rings/setup.py`, `scripts/omnigate_rings/decisions.py`, `tests/omnigate_rings/test_setup.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_setup.py`

Parallel example for US1 — prepare T007 and T008 together. Run T009 and T010 against those cases before T011. This is the first demonstration.

## Phase 4 · US2 · Select private and community work (P1)

Authorize one source per attempt on devices with different selections. Supply fixed capacity and clock facts for this story.

**Independent check** — Two customers with the same display name and three communities stay distinct. Relabel a private job and then change a result destination. Neither transfer succeeds.

- [X] T012 [P] [US2] [O] Author R01–R05 pairs for repeated purchases, community publication, personal acceptance, valid and misused invitations and moderated admission across multiple rings (FR-005, FR-006, SC-004). — files: `scripts/omnigate_rings/data/cases/R01/`, `scripts/omnigate_rings/data/cases/R02/`, `scripts/omnigate_rings/data/cases/R03/`, `scripts/omnigate_rings/data/cases/R04/`, `scripts/omnigate_rings/data/cases/R05/`, `tests/omnigate_rings/test_membership_cases.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_membership_cases.py`
- [X] T013 [P] [US2] [O] Author R06–R13 pairs across two devices for exclusive selection, mixed scope, removal, changed terms, relabeling, missing isolation and foreign results. Assert unchanged unrelated scopes (FR-007, FR-008, FR-009, SC-004). — files: `scripts/omnigate_rings/data/cases/R06/`, `scripts/omnigate_rings/data/cases/R07/`, `scripts/omnigate_rings/data/cases/R08/`, `scripts/omnigate_rings/data/cases/R09/`, `scripts/omnigate_rings/data/cases/R10/`, `scripts/omnigate_rings/data/cases/R11/`, `scripts/omnigate_rings/data/cases/R12/`, `scripts/omnigate_rings/data/cases/R13/`, `tests/omnigate_rings/test_source_cases.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_source_cases.py`
- [X] T014 [US2] [O] Define ring identity and idempotent provisioning by purchased instance. Validate independent community publication with steward, admission rule, terms, approved sources and data classes. Reject collisions and unauthorized provisioning (FR-005, R01, R02). — files: `scripts/omnigate_rings/data/schemas/ring.json`, `scripts/omnigate_rings/rings.py`, `tests/omnigate_rings/test_rings.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_rings.py`
- [X] T015 [US2] [O] Model private, open and moderated admission, single-use recipient-bound invitations, terms and affiliation. Refuse expired, pending, suspended or replayed authority and administrative rights (FR-006, FR-017, R03–R05). — files: `scripts/omnigate_rings/data/schemas/invitation.json`, `scripts/omnigate_rings/data/schemas/membership.json`, `scripts/omnigate_rings/membership.py`, `tests/omnigate_rings/test_membership.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_membership.py`
- [X] T016 [US2] [O] Bind an empty-by-default device selection to membership generation, accepted terms, owner approval and negotiated broker lease. Reject expired, expanded and label-only scope. Require new consent after terms change (FR-007, FR-017, R06–R10). — files: `scripts/omnigate_rings/data/schemas/selection.json`, `scripts/omnigate_rings/data/schemas/binding.json`, `scripts/omnigate_rings/selections.py`, `tests/omnigate_rings/test_selections.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_selections.py`
- [X] T017 [US2] [O] Bind each neutral job attempt to one authenticated source, tenant where applicable, qualified worker, reservation and destination. Register US2 operations. Recheck independent release, isolation and domain verification at each transfer. Block private community inputs, sensitive volunteer data and foreign results (FR-008, FR-009, SC-004). — files: `scripts/omnigate_rings/data/schemas/attempt.json`, `scripts/omnigate_rings/data/schemas/gate.json`, `scripts/omnigate_rings/attempts.py`, `scripts/omnigate_rings/decisions.py`, `tests/omnigate_rings/test_attempts.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_attempts.py`

Parallel example for US2 — run T012 with T013. Run T014 through T016 in sequence. T017 consumes the completed source bindings.

## Phase 5 · US3 · Set enforceable shares (P1)

Preview one whole-device offer and reserve resources under hard per-ring ceilings. Use pre-authorized synthetic sources.

**Independent check** — Verify all twelve amounts in the four-way example, an idle source and both orderings of a last-slot race. A 101% edit changes nothing.

- [X] T018 [P] [US3] [O] Author C01–C04 and X03 fixtures for a single source, four shares, 60% plus 25%, zero share, 101%, invalid precision, stale edits, rounding and overhead. Verify all twelve expected amounts independently (FR-010, FR-011, FR-012, SC-003). — files: `scripts/omnigate_rings/data/cases/C01/`, `scripts/omnigate_rings/data/cases/C02/`, `scripts/omnigate_rings/data/cases/C03/`, `scripts/omnigate_rings/data/cases/C04/`, `scripts/omnigate_rings/data/cases/X03/`, `tests/omnigate_rings/test_budget_cases.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_budget_cases.py`
- [X] T019 [P] [US3] [O] Author C05–C07 sequences with both arrival orders, lost replies, idle and battery changes, unsupported controls, uncertain termination and retained files. Assert one winner and exact counters at every step (FR-013, SC-003). — files: `scripts/omnigate_rings/data/cases/C05/`, `scripts/omnigate_rings/data/cases/C06/`, `scripts/omnigate_rings/data/cases/C07/`, `tests/omnigate_rings/test_reservation_cases.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_reservation_cases.py`
- [X] T020 [P] [US3] [O] Validate complete plan revisions and generate previews with exact basis points, paused shares, double flooring, safe capacity, unused amounts and separate job ceilings. Reject repeated IDs, excessive totals, infeasible offers and stale edits atomically (FR-010, FR-011, FR-012, SC-003). — files: `scripts/omnigate_rings/data/schemas/plan.json`, `scripts/omnigate_rings/budgets.py`, `tests/omnigate_rings/test_budgets.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_budgets.py`
- [X] T021 [P] [US3] [O] Evaluate intersecting device and ring windows, zone offsets, repeated local times, idle use, battery and executor capabilities. Fail closed on missing evidence and persist suspension through restart (FR-010, FR-013, C06). — files: `scripts/omnigate_rings/availability.py`, `tests/omnigate_rings/test_availability.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_availability.py`
- [X] T022 [US3] [O] Implement atomic device and ring reservation including overhead, slot caps and active pressure. Check both orderings and concurrent callers against a shared state. Reject borrowing, zero usable resources and duplicate attempt charges (FR-012, FR-013, SC-003). — files: `scripts/omnigate_rings/data/schemas/reservation.json`, `scripts/omnigate_rings/reservations.py`, `tests/omnigate_rings/test_reservations.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_reservations.py`
- [X] T023 [US3] [O] Connect admission, delivery, termination and reclamation to the reservation ledger. Hold uncertain resources after timeout or lost replies and release components once on evidence. Recheck retained bytes after selection removal (FR-013, C07, X03). — files: `scripts/omnigate_rings/reservations.py`, `scripts/omnigate_rings/attempts.py`, `scripts/omnigate_rings/decisions.py`, `tests/omnigate_rings/test_reclaim.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_reclaim.py`

Parallel example for US3 — prepare T018 and T019 together, then run T020 with T021. T022 joins their results before T023.

## Phase 6 · US4 · Stop participation safely (P1)

Make restrictions durable and distinguish revocation from device acknowledgement and cleanup.

**Independent check** — Revoke across two devices while one is offline. Reconnect it with a stale plan and late result. No stale grant returns and unrelated usage stays intact.

- [X] T024 [P] [US4] [O] Author P09 and C08–C10 sequences for pause, stop, lower ceilings, stale restart, offline withdrawal and reconnection. Reuse R08–R10 to prove scope of removal and no restored selections (FR-014, FR-015, SC-005). — files: `scripts/omnigate_rings/data/cases/P09/`, `scripts/omnigate_rings/data/cases/C08/`, `scripts/omnigate_rings/data/cases/C09/`, `scripts/omnigate_rings/data/cases/C10/`, `tests/omnigate_rings/test_control_cases.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_control_cases.py`
- [X] T025 [P] [US4] [O] Author X04 paired owner and steward reports. Include a foreign ring and forbidden content markers to show disclosure checks reject leaked or inferred totals, payloads and secrets (FR-016, SC-004). — files: `scripts/omnigate_rings/data/cases/X04/`, `tests/omnigate_rings/test_visibility_cases.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_visibility_cases.py`
- [X] T026 [P] [US4] [O] Define durable control transitions. Bound draining by deadline and grant expiry. Cancel on immediate stop, disable one selection, leave or suspend across devices and withdraw only the requested installation. Refuse implicit resume or restored memberships (FR-014, SC-005). — files: `scripts/omnigate_rings/data/schemas/control.json`, `scripts/omnigate_rings/controls.py`, `tests/omnigate_rings/test_controls.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_controls.py`
- [X] T027 [P] [US4] [O] Define usage and decision projections for owners and stewards. Verify current charges, CPU time, peak memory, storage, job counts, inactivity reasons and sanitized audit context. Exclude unrelated files, content, secrets and foreign scopes (FR-016, X04). — files: `scripts/omnigate_rings/data/schemas/usage.json`, `scripts/omnigate_rings/reporting.py`, `tests/omnigate_rings/test_reporting.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_reporting.py`
- [X] T028 [US4] [O] Reconcile restrictions before reconnect or resume. Block grants immediately on reduction, represent pending enforcement and cleanup, require fresh approval for increases and reject late results without affecting unrelated grants. Register US4 operations (FR-014, FR-015, FR-016, SC-004, SC-005). — files: `scripts/omnigate_rings/controls.py`, `scripts/omnigate_rings/decisions.py`, `scripts/omnigate_rings/attempts.py`, `scripts/omnigate_rings/reservations.py`, `tests/omnigate_rings/test_reconciliation.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_reconciliation.py`

Parallel example for US4 — prepare T024 and T025 together. T026 and T027 can then use separate fixtures. T028 integrates control and reporting decisions.

## Phase 7 · US5 · Demonstrate compatibility (P2)

Measure two independent readers against reviewed expectations using the same input bytes.

**Independent check** — Change a single result, omit one case and alter an accounting total. Detect each mismatch and identify the first differing field. Keep prior enrollment examples unchanged.

- [X] T029 [P] [US5] [O] Add X01 with existing fleet and volunteer examples and synthetic unsupported revisions. Run both strict legacy validators and prove original behavior, zero implicit ring rights and refusal of downgrade without a negotiated successor (FR-017, SC-006). — files: `scripts/omnigate_rings/data/cases/X01/`, `tests/omnigate_rings/legacy.py`, `tests/omnigate_rings/test_legacy.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_legacy.py`
- [X] T030 [P] [US5] [O] Define input, expectation, inventory and report schemas. Check pair integrity, scoped path resolution, duplicate or extra IDs, withheld expectations and deterministic offset data against small synthetic samples (FR-018, SC-002). — files: `scripts/omnigate_rings/data/schemas/input.json`, `scripts/omnigate_rings/data/schemas/expected.json`, `scripts/omnigate_rings/data/schemas/index.json`, `scripts/omnigate_rings/data/schemas/report.json`, `scripts/omnigate_rings/corpus.py`, `tests/omnigate_rings/test_corpus.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_corpus.py`
- [X] T031 [P] [US5] [O] Assemble the reviewed index with digests, owners, controls and expected effects. Run the Python reader over all 40 families. Detect missing requirements, malformed evidence and wrong reason precedence (FR-018, SC-002, SC-006). — files: `scripts/omnigate_rings/data/cases/index.json`, `scripts/omnigate_rings/reader.py`, `tests/omnigate_rings/test_reader.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_reader.py`
- [X] T032 [P] [US5] [O] Build the independent Node.js reader for every event and example using only neutral definitions and inputs. Check the full state transition history including rounded ceilings and sanitized reports. Prohibit shared evaluator imports and access to expectations (FR-018, SC-006). — files: `tests/omnigate_rings/independent/`, `tests/omnigate_rings/test_independent.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_independent.py`
- [X] T033 [US5] [O] Implement single-case and full CLI comparison of decisions, reasons, effects and counters. Test all exit codes, missing reader, altered result, removed case and off-by-one charge. Require exact three-way agreement for all 40 families (FR-018, SC-002, SC-006). — files: `scripts/validate-omnigate-rings.py`, `scripts/omnigate_rings/compare.py`, `tests/omnigate_rings/test_compare.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_compare.py`

Parallel example for US5 — T029 and T030 can proceed together. T031 and T032 then consume identical definitions independently. T033 joins their outputs.

## Phase 8 · Qualification and handoff

Prepare reproducible evidence for the upstream decision and separate adoption reviews.

**Independent check** — An incomplete comparison, undocumented release state or pilot claim without independent evidence must prevent a positive qualification record.

- [ ] T034 [O] Exercise the full comparison from the normal pytest suite. Record the tested source revision, tool versions, inventory digests, case totals, negative controls and compatibility results. Verify reproducibility, fail on skipped families and index the evidence (FR-018, SC-001, SC-002, SC-003, SC-004, SC-005, SC-006). — files: `specs/051-omnigate-ring-contracts/evidence/conformance.json`, `specs/051-omnigate-ring-contracts/evidence/qualification.md`, `README.md`, `tests/omnigate_rings/test_qualification.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_qualification.py`
- [ ] T035 [O] Document release and rollback criteria, successor review and explicit adoption or deferral per owner. Include signed update, restart, harmless tests, concurrent limits, withdrawal and restore evidence for separately approved pilots. Reject a readiness claim based only on offline success (FR-017, FR-018, SC-006). — files: `specs/051-omnigate-ring-contracts/evidence/handoff.md`, `README.md`, `tests/omnigate_rings/test_handoff.py` — verify: `python3 -m pytest -q tests/omnigate_rings/test_handoff.py`

Run T034 before T035. Keep publication and pilot approvals outside the offline suite.

## Dependencies and delivery

- **Foundation** — T001 and T002 precede T003–T006. Every story depends on
  the shared request, receipt and state definitions.
- **First demonstration** — complete US1 through T011. Demonstrate signup,
  independent install approval and a blocked ordinary job. This is the MVP
  for review of the signup contract.
- **Admission** — US2 uses US1 identity and setup evidence. US3 can exercise
  its arithmetic with fixed selections. Integrate T023 after T017 and T022.
  Use the same event order when comparing histories.
- **Withdrawal** — US4 combines US2 grants and US3 charges. T028 requires
  T017, T023, T026 and T027. Complete all P1 checks before claiming an
  end-to-end offline decision.
- **Qualification** — US5 follows the four P1 stories. T033 requires both
  readers. Run T034 and T035 after the complete comparison passes. Tasks
  marked `[P]` can proceed with the named peers once their prerequisites pass.
  Serialize edits to shared registration, evidence and index files.

## Exit criteria

Run the [quickstart](quickstart.md) and affected repository gates. Require
all 40 families, exact agreement, zero unauthorized transfers and a recorded
disposition for every review finding. Record open decisions explicitly.
A release owner must coordinate approved file versions, bundle manifest,
changelog, annotated tag, exact commit and digests at realization. Keep
publication, broker changes, consumer pins, live pilots and archive in their
respective review processes. No task grants access to a device or tenant.
