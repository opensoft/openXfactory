# Omnigate rings review and handoff

These gates apply to the [proposal](proposal.md) and [design](design.md).
The [owner decision](review/ratification.md) assigns the upstream shared
contracts to [feature 051](../../../specs/051-omnigate-ring-contracts/spec.md).
Downstream pilots have their own approval and release records.

## 1. Proposal review

- [x] 1.1 Cross-checked the four deltas and recorded the [overlap dispositions](review/ratification.md#overlap-review), including the separately governed successor enrollment profile.
- [ ] 1.2 Walk through the public, clinic-only and multi-ring journeys with an owner and a ring steward. Capture decisions on independent admission, personal device eligibility, limits, revocation and data release in the review record.
- [x] 1.3 Regenerated the ledger for [PR #1386](https://github.com/opensoft/openXfactory/pull/1386) with `python3 -B scripts/validate-sequenced-after.py . --seed-ledger --moved-by '#1386'`. Verified that only this change and `add-xfactory-installer-repository` moved and that `--ledger-diff` reported a consistent ledger.
- [x] 1.4 Verified the pinned strict OpenSpec and repository proposal checks for [911804c8a](https://github.com/opensoft/openXfactory/commit/911804c8ad9d9e9e10bc6609d2a28e0d35f0c2f8). Recorded [Brett Heap's ratification](review/ratification.md) on 2026-12-23.

## 2. Neutral contract handoff

- [x] 2.1 Linked the single upstream [feature 051](../../../specs/051-omnigate-ring-contracts/spec.md). Its [traceability matrix](../../../specs/051-omnigate-ring-contracts/traceability.md) maps the twelve requirements and 36 scenarios to owners, expected decisions and evidence sources.
- [ ] 2.2 Specify public signup, owner consent and installation lifecycle against [participation](specs/omnigate-participation/spec.md) and [intake](specs/workstation-intake/spec.md). Demonstrate that personal signup requires no employer and that neither route can bypass a managed restriction.
- [ ] 2.3 Define versioned membership, invitation, device selection and attempt records against [rings](specs/omnigate-rings/spec.md). Verify two synthetic clinics, three communities, independent per-device choices, invitation replay and removal of one membership.
- [ ] 2.4 Specify reservation, plan revision and usage behavior against [compute sharing](specs/omnigate-compute-sharing/spec.md). Reproduce the four-way example, a partial split and a single private ring. Reject oversubscription, duplicate reservations, stale plans and rounding above a limit.
- [ ] 2.5 Demonstrate concurrent admissions, changed owner limits, local stalls, reboot and loss of connectivity using a deterministic conformance suite. Check combined counters, user-visible pending states and eventual reclamation.
- [ ] 2.6 Prove source separation with synthetic inputs. Verify denial before input delivery for unauthorized origin, stale policy, wrong tenant, unavailable isolation and a private job submitted to a community. Refuse foreign, unverified and revoked results.

## 3. Compatibility and adoption

- [ ] 3.1 Review version negotiation and the successor enrollment decision with the broker owner. Revalidate the existing fleet and volunteer examples unchanged and show that existing leases and older clients acquire no ring rights.
- [ ] 3.2 Record the neutral feature's merged revision, conformance results and versioning decision. Require the contract release inventory, compatibility results and release evidence before any consumer claims support.
- [ ] 3.3 Deliver independently reviewable acceptance criteria to identity, installer, enrollment, worker, managed delivery, dispatch and domain owners. Record acknowledgement or explicit deferral for each, with no implicit live rollout.
- [ ] 3.4 Define the downstream pilot evidence record. Require signed download and update checks, automatic preparation, restart recovery, harmless per-ring tests, concurrent limits, withdrawal and rollback on separately authorized devices before enabling real jobs.
- [ ] 3.5 Verify the upstream feature and review have landed before archiving. Keep contract availability, per-factory adoption and live device qualification separately identified in the handoff.
