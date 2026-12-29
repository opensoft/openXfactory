# Design: adopt-medxsoft-repository-identity

## 1. Decision provenance

The transfer of `opensoft/MedxFactory` and `opensoft/MedxEHR` to `MedxSoft`
happened on 2026-08-26 and is not a decision this packet takes or reopens. The
operational rewiring — git remotes, the aggregation `.gitmodules`, and the
`medx-roottruth-install` deploy manifests and pins at `d028336` — landed the
same day, outside OpenSpec, correctly: none of it is contract-governed content.

What this packet decides is the treatment of the remaining, governed half, and
the per-surface disposition set (rename / add mapping / leave verbatim) was
settled before authoring and relayed to the authoring session. No verbatim
wording reached it, so none is quoted; `.openspec.yaml` records approver, date
and mechanism instead.

## 2. Why the layer-vocabulary pattern, and not a sweep

`adopt-subject-tenant-domain-vocabulary` (archived 2026-07-23) solved the same
class of problem: a name in wide use across the corpus had to change, some of
its occurrences could not be edited, and a naive sweep would either break pinned
consumers or falsify records.

Its answer had three moving parts, and all three transfer directly:

| that change | this change |
| --- | --- |
| rename the LIVE surfaces to Subject / Tenant / Domain | rename only current assertions identified at integration |
| FREEZE released machine spellings byte-stable (`customer_subject_ref`, role kinds, `$id`s) | preserve archived packets, dated records and attribution verbatim |
| publish `contracts/policies/layer-vocabulary.yaml` so a frozen spelling resolves by lookup | verify or append each transfer in `contracts/policies/repository-identity.yaml` |

The differences are worth stating, because they are what makes this the smaller
change of the two. There is **no machine-identifier freeze problem here**: no
schema, field name, `$id` or `contract_id` encodes the owner segment, so nothing
is deferred to a major bundle and nothing waits on `contract-v2.x`. And the
frozen set here is frozen for a DIFFERENT reason — not because a consumer pins
it, but because a record must keep saying what was true when it was written.

## 3. The freeze boundary, stated as a test

Before editing, capture the exact integration commit. Enumerate all occurrences
of `opensoft/MedxFactory` and `opensoft/MedxEHR` across its tracked blobs,
including URLs, comments and multiple matches per line. Exclude only this
packet (`openspec/changes/adopt-medxsoft-repository-identity/`) from the
proposal comparison. Record the identity, path, byte range, context and
disposition of each match. Classify by use, including within a single file.
File the reproducible scan and results as change evidence. Count distinct
paths by their combination of dispositions so a mixed file counts once.

| Disposition | Test and treatment |
| --- | --- |
| Live | The reference asserts a current identity. Rename it and verify the canonical replacement. This includes `PINNED_TABLE` because it pins the live fixture. |
| Frozen | The passage records history. Keep archives, dated evidence, decisions, verification tables, the README transfer record and policy preamble byte-identical. |
| Lookup | A `transfers[].former` key identifies the old address for resolution. Retain an exact completed row. Account separately for any new keys. |
| Excluded | Record each exclusion and its reason. Preserve unrelated examples such as the historical `GH_REPO` usage. Record matches in another lane's unmerged change as NOT SWEPT with the owner named, leaving edits to that owner. |

Bare names and already canonical addresses stay unchanged outside the former-name
counts. Apply the promoted `repository-identity` rules for unmerged work,
covered material and authorization scopes if the scan finds them.

For each protected file save its path and raw blob digest. For a mixed file,
also delimit the protected passage by stable context and save its exact bytes.
Compare the same paths and protected bytes against the final candidate.
Allow just the reviewed live edits and bookkeeping outside those passages.
For the policy, require the entire original blob as an unchanged prefix and
allow only verified missing rows after it. Re-scan the candidate and reconcile
every occurrence, including new lookup keys and any dated release notes.
Reject missing, moved or altered evidence, unclassified matches and remaining
live former names in scope even when aggregate totals agree. Repeat from a fresh
baseline after any rebase.

## 4. The consequence nobody would guess: the sort order moves

`contracts/hermes-runtime/fixtures/domain-regression-inventory.yaml` lists its
five entries bytewise sorted by repository, and
`tests/hermes_runtime_contracts/test_domain_regression.py:259` asserts exactly
that:

```python
assert repositories == sorted(repositories, key=lambda value: value.encode("utf-8"))
```

At `7ed23382f`, `MedxSoft/MedxFactory` moves from **fourth to first**.
`M` (0x4D) precedes both `c` (0x63) in `codeXfactory/codexFactory` and `o`
(0x6F) in `opensoft/…`. Recompute the order at integration. Move
`PINNED_TABLE` with the fixture in the same commit because the test compares
it with `entries` by `zip` in document order.

The negative fixtures under `fixtures/regression/` are respelled for
consistency; their ordering is not asserted by any test and the validator does
not check order, and in `duplicate-repository.yaml` the deliberate duplicate is
`opensoft/AdxFactory`, so the reorder cannot disturb what those fixtures prove.
The `opensoft/LegalxFactory` exclusion row is untouched: that repository was not
transferred.

## 5. Version treatment, derived rather than assumed

The original six-member estimate missed two normative documents. At both
`contract-v2.0` and `contract-v4.9` the same **eight** live targets are direct
non-editorial members.

- `contracts/hermes-runtime/fixtures/domain-regression-inventory.yaml` and
  the three negative regression fixtures in task 2.3
- `contracts/hermes-runtime/README.md`
- `docs/contract-versioning-policy.md`
- `docs/terminology-and-repo-topology.md`
- `docs/xfactory-domain-factory-model.md`

At integration read `contract_bundle_version` from `contracts/manifest.yaml`.
Intersect the actual changed paths with the declared digest inventory and
separate `EDITORIAL` as defined in `scripts/doc_health/release_inventory.py`.
Compare raw blob digests and modes before and after. Report pre-existing
drift separately. Changing either of the last two documents in isolation
must produce an `ERROR` for that path under `release-inventory-drift`.

Neither historical inventory directly includes `contracts/policies/repository-identity.yaml`.
A policy-only edit can therefore leave the direct comparison clean and still
invalidate the manifest's per-file SHA-256. Check that registration independently
in every case, even if a later inventory also lists the policy.

Two rules then decide the treatment, and neither leaves discretion:

1. `docs/contract-versioning-policy.md` § "What a red `verify-commit` at HEAD
   means" — a mismatch on a non-editorial member "is a defect: a normative
   contract's bytes moved while the repository went on declaring a bundle that
   describes different bytes". **The remedy is a release cut, never a
   hand-edit**, and the same section forbids adjusting
   `contract_bundle_version` to make a comparison succeed.
2. The change class is **Additive (minor)**: values move, no required field is
   added, no shape is removed, and no role or vocabulary SEMANTICS change — the
   sense in which the policy's Breaking class uses "vocabulary" is the
   layer-role vocabulary, which this does not touch. `contract_schema_version`
   stays at 1.

Use the next available additive minor at integration, **allocated at
realization** through the policy's Bundle Realization Order. No number is
reserved in this proposal, because the policy forbids reserving one before merge
order is known.

One operational consequence is recorded in the CHANGELOG at the cut rather than
left to be discovered: release engineers resolving the denominator pass
`--domain-repo <canonical-repo>=<checkout>`, and **the key to pass for the
medical domain becomes `MedxSoft/MedxFactory`** from that bundle forward. It is
a migration note, not a deprecation: there is no shape that could accept both
spellings, and a consumer on an older bundle keeps using the older key with the
older bundle, which still verifies at its own tag.

### Existing registration, 2026-12-29

The `adopt-codexfactory-repository-identity` task 1.1 amendment of 2026-09-08
and `contracts/manifest.yaml` establish the policy and its one registration.
At the integration revision and after each rebase, verify a single registration
by ID and path and its SHA-256 over the unmodified policy blob. Validate both
transfers against confirmation evidence, `field_rules` and `pending_row_rule`
before writing either. Preserve prior rows, comments, approval provenance,
header and registration metadata. Reject duplicate, conflicting, pending,
malformed or unproved mappings. An exact completed row is retained as written.

| Exact completed rows present | Append | Retain | Policy SHA-256 in manifest |
| ---: | ---: | ---: | --- |
| 0 | 2 | 0 | Update from final bytes |
| 1 (either transfer) | 1 | 1 | Update from final bytes |
| 2 | 0 | 2 | Verify unchanged |

Keep one registration. Verify its digest again after the edit. The release
entry identifies which transfers were added and which retained, with actual
counts. A retry with both rows present leaves the policy and its digest
unchanged. The live rename and bundle checks still apply independently.

## 6. Why extend repository-identity

The promoted repository-identity capability now exists. The original alternative was hanging the rule
on `repo-boundary-governance`, which already spells `opensoft/…` three times.
It was rejected because that capability's requirements are about WHICH
repository holds WHICH authority, and an identity rule placed inside an
ownership boundary would make every future transfer read as a boundary change —
exactly the confusion `adopt-subject-tenant-domain-vocabulary` avoided by not
hanging layer naming on `hermes-domain-overlay`.

## 7. Non-goals

- **Renaming anything in `installs/hermes-install`.** It consumes openxFactory by
  pin; its `config/negative/duplicate-domain-layer.manifest.yaml` names the old
  owner and is a separate act in that repository at its next pin bump — the same
  disposition the vocabulary change gave the same repository.
- **Re-doing, blessing, or governing the operational rewiring** already landed on
  2026-08-26.
- **Sweeping the four untransferred DomainxFactory repositories**, whose
  identities did not move.
- **Adding a check family.** No deterministic family is added, removed or
  renumbered, and no family enumeration is restated. Whether a family should
  ever verify that no live surface names a mapped former identity is a later
  question; the mapping this change publishes is the input such a family would
  need, and building it here would be a second change riding a first.
