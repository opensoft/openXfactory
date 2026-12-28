# Governance and implementation handoff

Status: ratified
Ratified by: standardize-headless-api-first-factories

The [owner decision](review/ratification.md) authorizes one upstream Speckit feature. These are review, handoff and evidence gates for the
[proposal](proposal.md) and [migration plan](design.md#phased-migration-plan).
Domain changes and the later mandatory release require their own decisions.
No downstream completion is implied by closing this upstream change.

## 1. Inventory and ratification

- [x] 1.1 Review DTN-027 against the three pinned source observations, confirm each at its pinned commit and record any later evidence that changes readiness. Verify the register identifies the neutral boundary, owners and domain exclusions.
- [x] 1.2 Review all five deltas against existing job, workflow, authority, credential, release and conformance requirements, including conformance pack membership and parked-decision delivery. Record the disposition of any overlap and verify strict validation.
- [x] 1.3 Record the [revision request](review/revision-request-2026-12-20.md) against the original draft and its [disposition](review/decision-request.md) against the revised packet. This step closes the revision request only.
- [x] 1.4 Record [Brett Heap’s explicit ratification](review/ratification.md) at `990ef6ef9` of the opt-in profile and three pilot plans only, with the component scope and all referenced revisions or digests.

## 2. Upstream realization

- [x] 2.1 Link [upstream feature 050](../../../specs/050-headless-factory-profile/spec.md), its [implementation plan](../../../specs/050-headless-factory-profile/plan.md), [68 tasks](../../../specs/050-headless-factory-profile/tasks.md) and [traceability](../../../specs/050-headless-factory-profile/traceability.md) for all 15 requirements and 78 scenarios. Domain owners retain their own adoption work.
- [ ] 2.2 Require the feature to demonstrate the contract validator and the tracking and recovery decision tables on neutral fixtures. Verify reproducible artifacts, Node and Python interpreters that share only the tables, and identical required outcomes.
- [ ] 2.3 Verify the pinned profile gate and starter templates on clean, upgrading and deliberately nonconforming synthetic domains. Check prior-pin behavior, opt-in failures, required-edition enforcement, separate pilot and released pins, missing or mismatched digests, an unauthorized or overdue hold, a missing edition review, missing required operating evidence, and a second scaffold run that preserves local overlays.
- [ ] 2.4 Review fault and reversal evidence for UI removal, disconnection, identity revocation, uncertain effects, stale ownership, a stalled owner resuming after takeover, alias retries, expired keys, store restore, peer incompatibility, quiet consumers and restoration with original history. Verify that the driver issued every request itself, that replayed observations and the seeded-defect run fail, and that missing or skipped required checks cannot pass. Include an approved fixture-only scope, lost acknowledgements across expiry, generation-only providers, restoration without complete history, stalled unrelated jobs, first releases and withdrawn rollback targets.

## 3. Release and adoption handoff

**Partly paused on 2026-12-27.** The three pilots (3.2–3.4) continue. Don't land the migration-hold or required-edition rules or start 3.5 and 3.6. See the [pause record](review/pause-2026-12-27.md).

- [ ] 3.1 Verify the provisional profile’s realized commit and file digests on main and its absence from the contract bundle manifest. Record the verified identity. Keep the four released checks and add the fifth from the independently verified profile checkout. A digest change invalidates dependent results.
- [ ] 3.2 Issue the codeXfactory pilot brief with its full inventory, Portfolio ownership, independent InkRouter receipts, scoped billing, separate browser evidence and closure of its release review findings. Verify the brief requires closure of R1–R10 and disposition of follow-ups, the provider guarantee for each adapter, the adapter retirement hold and rollback on the integrated head.
- [ ] 3.3 Issue the opsXfactory pilot brief with its full inventory, Python portability, a scoped machine identity for the report API, report isolation, single-owner collection and independent console rollback. Verify it distinguishes public preview, signed-in, local demo and report-mount evidence.
- [ ] 3.4 Issue the medXfactory pilot brief with its full inventory, synthetic inputs, separate authorities, purpose-bound keys, revocation and custody checks. Verify the owner approves its fixture-only scope. Exclude real data and clinical execution authority. Leave hosted, managed and real-data claims unverified.
- [ ] 3.5 After all three pilot outcomes and any required retests, verify a distinct additive minor release against the final tested digest. Record the dispositions, compatibility statement, release inventory, matching changelog, realized commit, file digests, annotated tag and transition to a single bundled pin. Deferring a mandate must leave opt-in adoption available.
- [ ] 3.6 Record a separate follow-on decision or explicit deferral for mandatory enforcement, starter defaults and compatible assembly pins. Require a full warning minor, breaking-release approval and current migration dispositions for every remaining domain before enforcement.
- [ ] 3.7 Before archive, verify the upstream implementation merged on its declared target, required checks ran green, release evidence is linked and the implementation handoff is complete. Keep adoption status per domain and advance DTN-027 only on demonstrated adoption.
