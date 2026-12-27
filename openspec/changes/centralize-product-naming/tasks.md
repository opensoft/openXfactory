## 1. Review the naming decision

- [x] 1.1 Review the [reference](../../../docs/product-naming-and-terminology.md) and [requirements](specs/product-naming/spec.md) together. Record a disposition for each scenario, including leadership across multiple subjects, the Foundry under xMuscle and Interlock's proposed status.
- [x] 1.2 Check the five diagrams against the [design](design.md#keep-the-vocabulary-and-its-diagrams-together). Trace a job and its result, classify the two simulation examples, and verify the five archetypes against the Omnigent contract.
- [x] 1.3 Compare provider names, layer keys, domain aliases and product names with the cited records. Record any exclusions and the approval, deferral or rejection of the exact reviewed revision separately from the owner's naming decision.

## 2. Adopt the reference after ratification

- [x] 2.1 Cite the ratification and reconcile the README, architecture guide and party ladder. Follow each link to the same reference and verify that current prose reserves Formen for the three leaders.
- [x] 2.2 Check the [migration plan](design.md#migration-plan) against changed paths. Verify that historical records, release members, frozen keys, aliases and installer names remain intact. Record release-managed follow-up separately.
- [x] 2.3 Exercise the scenarios from the README. Verify that a reader can distinguish xMuscle from the Foundry, the host from a worker, shared infrastructure from shared authority, and derived outputs from authoritative records.

## 3. Verify and publish

- [x] 3.1 Once a pull request exists, regenerate the sequencing ledger with its actual number using `scripts/validate-sequenced-after.py`. Inspect the generated rows and require `--ledger-diff` to pass before landing.
- [x] 3.2 Verify proposal origin, realization declarations, links, rendered diagrams and pinned strict OpenSpec validation. Record results for the exact landing revision, including pre-existing dispositions.
- [ ] 3.3 After landing, verify review coverage for the new specification before promotion. Refresh archived links, preserve the naming decision and confirm that the lifecycle citation is valid and Interlock remains proposed absent a separate decision.

## Verification for PR #1392

For the revision recording the [PR](https://github.com/opensoft/openXfactory/pull/1392)
ledger row, the proposal origin, code surface, target release, scope,
arrival and ledger checks passed. The generated ledger changed only the
`centralize-product-naming` row. The 291 entries match the corpus.

All five diagrams rendered with titles and descriptions. The link check
covered 112 local references, 10 pinned GitHub file or tree references
and three related pull requests. See the [scenario review](review/ratification.md#scenario-review).

Pinned strict validation passed for this change. The full OpenSpec sweep
reported 166 passes and one previously accepted exception in
`add-chain-attestation`. The separate document health scan found 13
origin issues on other proposals. This change modifies none of them.
