# Tasks: adopt-medxsoft-repository-identity

**NOTHING IN THIS FILE IS PERFORMED BY THE PROPOSAL.** Every rename below is
implementation work for a later apply step. The proposal declares the identity
and the disposition; the tasks execute them.

## 1. Establish the baseline and verify the transfer mapping

- [ ] 1.1 Before edits, record the integration SHA. Follow design § 3 to
      enumerate `opensoft/MedxFactory` and `opensoft/MedxEHR` in tracked
      blobs outside this packet. Save paths, contexts, occurrence and file
      counts by identity, dispositions, protected bytes and digests. File
      the scan and results as evidence. Resolve differences from the proposal
      snapshot. Use the integration live set for tasks 2 and 3. Line numbers
      below are locators at `7ed23382f` only.
      Verify `contracts/policies/repository-identity.yaml`
      (`schema_version: 1`, `kind: repository_identity`, `policy_id: repository-identity-v1`)
      and task 1.3's registration before writing. Check confirmation evidence
      for both transfers to `MedxSoft/MedxFactory` and `MedxSoft/MedxEHR` with
      `transferred_on: 2026-08-26` and `transfer_state: complete`. Check exact
      owner case and redirect expiry on name reuse.
      Stop before either edit for a pending, malformed, duplicate, conflicting
      or unproved mapping. Keep identical completed rows. Append only missing
      confirmed rows.
- [ ] 1.2 Verify the owner-only rule. Preserve the preamble, rules,
      attribution, all existing rows and the `opensoft/codexFactory` to `codeXfactory/codexFactory`
      confirmation. Verify resolution by lookup without redirects.
- [ ] 1.3 Require exactly one `contracts/manifest.yaml` registration matching
      both `repository-identity` and the policy path. Reject missing, duplicate
      or inconsistent IDs or paths and a stale SHA-256 over the original blob.
      Preserve version, compatibility, adapter owner, consumption rule and all
      other registration metadata. If policy bytes changed, update just that
      registration's `sha256` from the final blob in task 5.3. Otherwise leave
      the digest untouched. Verify uniqueness and digest equality in both cases.
      Test zero, either one and both exact matches per design § 5, a second
      run with no additions and a conflict that prevents even a partial write.

## 2. Rename the live normative contract surfaces

Do 2.1 and 2.2 in ONE commit: the test pins the fixture row-for-row and in
document order, so a split commit is red by construction.

- [ ] 2.1 `contracts/hermes-runtime/fixtures/domain-regression-inventory.yaml`:
      respell the `repository:` of the medx entry to `MedxSoft/MedxFactory`
      **and re-sort `entries` bytewise by repository**. At `7ed23382f` this
      moves the entry from fourth to first, ahead of `codeXfactory/codexFactory`.
      Leave `commit`, `stack_path`, `stack_digest`, `domain_id`,
      `expected_contract_ref`, `expected_contract_schema_version` and
      `expected_result` byte-identical: the repository content did not move.
      Leave the `opensoft/LegalxFactory` exclusion row untouched.
- [ ] 2.2 `tests/hermes_runtime_contracts/test_domain_regression.py`: respell
      and REORDER `PINNED_TABLE` to match, keeping its "bytewise sorted by
      repository" comment true. Confirm
      `test_realized_inventory_matches_the_pinned_table_value_for_value`
      (line 238, which `zip`s the table against `entries` in document order)
      and its `sorted(..., key=lambda value: value.encode("utf-8"))` assertion
      at line 259 both pass.
- [ ] 2.3 Respell the medx `repository:` in the three negative fixtures
      `contracts/hermes-runtime/fixtures/regression/digest-mismatch.yaml`,
      `duplicate-repository.yaml`, and `missing-exclusion-reason.yaml`. Verify
      each still produces EXACTLY the finding it exists to produce — the
      deliberate duplicate in `duplicate-repository.yaml` is
      `opensoft/AdxFactory` and must stay the reported one.
- [ ] 2.4 `contracts/hermes-runtime/README.md` (~line 126): respell the
      denominator enumeration and put the name in its new sorted position in
      the prose list, so README order and fixture order agree.
- [ ] 2.5 `contracts/omnigent/examples/fixtures/negative/manifest-dual-domain-overlay.yaml`
      (~line 18): respell `repository:`. Confirm the fixture still fails for
      the dual-domain-overlay reason and for no other.
- [ ] 2.6 `examples/installation/domain-overlay-examples.yaml` (~line 8):
      respell `domain_factory_repo:`.

## 3. Rename the live documents

- [ ] 3.1 `docs/architecture.md` (~line 27) — the DomainxFactory enumeration.
- [ ] 3.2 `docs/workflow-contract.md` (~line 111).
- [ ] 3.3 `docs/terminology-and-repo-topology.md` (~line 208).
- [ ] 3.4 `docs/omnigent-constitution.md` (~line 45).
- [ ] 3.5 `docs/contract-versioning-policy.md` (~line 449) — the
      supported-domain regression denominator enumeration. Keep the enumeration
      order consistent with the re-sorted fixture.
- [ ] 3.6 `docs/xfactory-domain-factory-model.md` — FIVE occurrences (~297,
      ~883, ~885, ~924, ~1495), including the
      `https://github.com/opensoft/MedxFactory` URL and the
      `stack_repo: github.com/opensoft/MedxFactory` line.
- [ ] 3.7 `README.md` — two live occurrences (~417, ~509). Preserve the
      OpenSpec transfer record including both former identities (~2919–2920).
- [ ] 3.8 Add a one-line note to `docs/terminology-and-repo-topology.md`
      pointing at `contracts/policies/repository-identity.yaml` as the resolver
      for former identities, so the freeze rule is discoverable from the
      topology document rather than only from this packet.

## 4. Verify the freeze — the surfaces that MUST NOT move

- [ ] 4.1 Compare candidate paths and raw blob digests against task 1.1
      for every frozen file, including later archives, active evidence, the
      dated decision, the `specs/005-customer-subject-runtime/` tables and
      `specs/030-realize-codexfactory-identity/research.md`. Compare exact
      protected bytes in mixed files, including the README transfer record
      and the policy's original bytes (including preamble lines 31–32).
      Reject any deletion, move or substitution. Prove that a changed passage
      in a newer archive fails even with unchanged occurrence and file counts.
- [ ] 4.2 Repeat the scan for both former identities after edits and on the
      final candidate. Reconcile each live replacement, unchanged
      historical passage, justified exclusion and retained or newly added
      lookup key to the baseline. Account for new dated release evidence
      separately. Report other lanes' NOT SWEPT matches by owner. Require
      zero live former references in scope and zero unexplained differences.
      Verify lookup of every preserved former address.
- [ ] 4.3 Confirm no BARE `MedxEHR` or `MedxFactory` member name was edited —
      `--aggregate-members MedxFactory,openChart,MedxEHR,HealthLinc` in the
      doc-health workflow, the `medx-clinical` dashboard grouping, and their
      tests are correct before and after, a transfer moving only the owner.

## 5. Cut the contract bundle

- [ ] 5.1 Run `python3 -m pytest tests/hermes_runtime_contracts` and
      `scripts/validate-hermes-runtime-contracts.py` green on the renamed tree
      before cutting the bundle.
- [ ] 5.2 Follow the Bundle Realization Order in `docs/contract-versioning-policy.md`.
      Fetch and rebase onto the final integration point. Immediately recheck
      bundle and tag availability and allocate the next available additive
      minor. No number is reserved. Restart this allocation on a new base.
      Then repeat tasks 1–4 and 5.1 against that integration commit, deriving
      additions and retentions from its unmodified policy.
      Read its declared bundle and intersect all planned changes with its
      inventory, separating editorial paths. Record prior drift and compare
      changed digests and modes before the cut. Verify that changing either
      `docs/terminology-and-repo-topology.md` or `docs/xfactory-domain-factory-model.md`
      alone triggers drift on that member in each historical inventory
      (eight non-editorial targets in both `contract-v2.0` and `contract-v4.9`).
      Show that a policy-only change fails the stale manifest digest check
      even without direct inventory membership.
- [ ] 5.3 In one atomic candidate commit include the live edits, any missing
      rows, `contracts/manifest.yaml` (`contract_bundle_version` and only the
      policy digest change warranted by 1.3), and `contracts/CHANGELOG.md`.
      Name both transfers, report the actual added and retained rows by
      identity and count, record the digest outcome, list measured changed
      members and include the `--domain-repo` key migration note. Build
`contracts/releases/<tag>.digests.yaml` with
      `python3 scripts/validate-contract-release.py build --tag <tag> --output contracts/releases/<tag>.digests.yaml`.
      Reconcile the final diff to 5.2. Recheck the digest and repeat task 4
      against the saved baseline. Never hand-edit an inventory.
- [ ] 5.4 On the exact candidate, require every gate and independent review.
      Run `python3 scripts/validate-contract-release.py verify-commit --commit <sha>`
      and `python3 scripts/validate-hermes-runtime-contracts.py --domain-repo-root <mirror>`.
      Resolve every inventoried domain (all five on this baseline) from exact
      Git objects. A mirror with only the former medical key must fail with
      dependency exit 2. With `MedxSoft/MedxFactory` present, verify the original
      pinned stack blob and digest. An unflagged run does not test resolution.
      Land only the reviewed commit. If its identity changes, repeat all gates
      and reviews on the new candidate. Before tagging the published commit run
      `python3 scripts/validate-contract-release.py verify-promotion --commit <sha> --remote <remote> --tag <tag>`.
      Publish the annotated tag at that commit and, in an independently
      refreshed checkout, run
      `python3 scripts/validate-contract-release.py verify-tag --remote <remote> --tag <tag>`.
- [ ] 5.5 Re-run doc-health and require zero `release-inventory-drift`
      findings after the cut. Recheck prior pinned bundles without changing
      an existing release file or tag.

## 6. Corpus bookkeeping

- [ ] 6.1 Verify the existing README OpenSpec record and doc index entry
      for `contracts/policies/repository-identity.yaml`. Preserve the dated
      proposal evidence and avoid duplicate entries.
- [ ] 6.2 `OPENSPEC_TELEMETRY=0 openspec validate adopt-medxsoft-repository-identity --strict`
      and `--all --strict` green.
- [ ] 6.3 Run `python3 openxFactory/scripts/sync-notebooklm-books.py . --apply`
      after the doc changes land, per the projection workflow.

## 7. Named follow-ons — NOT performed here

- [ ] 7.1 `installs/hermes-install`
      `config/negative/duplicate-domain-layer.manifest.yaml` names the old
      owner. That repository consumes openxFactory BY PIN and is untouched
      until its next pin bump; a separate act in that repository, on the same
      disposition `adopt-subject-tenant-domain-vocabulary` gave it in 2026-07.
- [ ] 7.2 Whether a deterministic check family should verify that no live
      surface names a mapped former identity. The mapping published by task 1
      is the input such a family needs; building it here would be a second
      change riding a first.
