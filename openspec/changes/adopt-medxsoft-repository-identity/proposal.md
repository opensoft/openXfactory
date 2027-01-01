---
code_surface: openxFactory (At realization, classify both former identities at the integration revision. Rename live references only. At `7ed23382f` the 20 live `opensoft/MedxFactory` references across 15 files are listed below. Reorder the regression fixture and `PINNED_TABLE` together. Preserve frozen paths and bytes, including the README transfer record and policy preamble. Append only missing confirmed mappings to `contracts/policies/repository-identity.yaml`, update its single `contracts/manifest.yaml` digest only if policy bytes change and record actual additions and retentions in `contracts/CHANGELOG.md`.)
target_release: next additive contract bundle (allocated at realization per docs/contract-versioning-policy.md, no minor reserved). Eight live rename targets are non-editorial members of both `contract-v2.0` and `contract-v4.9`. Measure the actual intersection again at integration. Verify the policy digest separately. Published bundles remain byte-identical.
Status: draft
Proposed: 2026-08-27
Origin: The GitHub transfer of `opensoft/MedxFactory` and `opensoft/MedxEHR` to the `MedxSoft` organization on 2026-08-26, and the per-surface disposition set relayed with it. Operational rewiring (git remotes, aggregation `.gitmodules`, `medx-roottruth-install` deploy manifests and pins) landed the same day outside OpenSpec; this packet exists for the part that did not — repository identity inside governed contract content.
---

# Proposal: adopt-medxsoft-repository-identity

## Why

**A governed repository moved organizations and openxFactory's contract content
still names it at its old address.** On 2026-08-26 `opensoft/MedxFactory` and
`opensoft/MedxEHR` were transferred to `MedxSoft`. The operational half was
rewired the same day and is not in question here.

The half that remains is not operational. `opensoft/MedxFactory` is a
**normative value** in openxFactory. The following locations are from
`7ed23382f`.

| where | what it is |
| --- | --- |
| `contracts/hermes-runtime/fixtures/domain-regression-inventory.yaml:29` | the canonical repository key of one of the five entries in the supported-domain regression DENOMINATOR that gates every bundle publication |
| `contracts/hermes-runtime/fixtures/regression/{digest-mismatch,duplicate-repository,missing-exclusion-reason}.yaml` | the same key inside three negative fixtures that prove the denominator's failure modes |
| `contracts/hermes-runtime/README.md:126` | the prose enumeration of that denominator |
| `contracts/omnigent/examples/fixtures/negative/manifest-dual-domain-overlay.yaml:18` | the `repository:` of a domain overlay in a negative omnigent manifest fixture |
| `examples/installation/domain-overlay-examples.yaml:8` | `domain_factory_repo:` in the canonical installation example |
| `tests/hermes_runtime_contracts/test_domain_regression.py:73` | `PINNED_TABLE`, which pins the fixture row-for-row |
| seven governance documents (two live README mentions, five in the domain factory model and one in each of the other five documents) | the repository named as the medical domain's canonical home |

**The redirect is a grace period, not an identity.** GitHub redirects the old
owner today and stops the moment `opensoft` reuses either name — a real
possibility for a name that organization used for months. Governed content that
resolves only through a redirect is content whose correctness depends on nobody
creating a repository, which is not a property a contract may rest on.

The same file can carry different obligations. In `README.md` two statements
identify the current repository and a dated entry records the transfer from
its former owner. Change the two live references and preserve the record.

## The precedent this follows, cited

`adopt-subject-tenant-domain-vocabulary` (archived 2026-07-23) is the
controlling exemplar and this change mirrors it deliberately:

- It renamed the LIVE normative surfaces (canon prose, new contract families)
  and froze the RELEASED machine spellings byte-stable — `customer_subject_ref`,
  role kinds `customer|client|domain`, `$id`s — because pinned consumers resolve
  them.
- It published `contracts/policies/layer-vocabulary.yaml` (`schema_version: 1`,
  `kind: layer_vocabulary`) whose `legacy_mapping` makes every frozen spelling
  machine-interpretable, and stated the rule that a frozen identifier is read
  THROUGH the mapping and never renamed ad hoc.
- It added a NEW capability (`layer-vocabulary`) rather than bolting the naming
  rule onto an existing one, because no promoted capability owned naming.

This change is the repository-identity instance of that pattern:
`contracts/policies/repository-identity.yaml` is the sibling of
`layer-vocabulary.yaml`, and `repository-identity` is the sibling capability.

## What Changes

- **Extend the existing `repository-identity` capability** (four ADDED requirements, no
  MODIFIED block anywhere): what canonical repository identity is and where the
  current spelling is owed; the obligation to publish a transfer mapping
  machine-readably; the freeze on immutable and dated records; and the change
  class a transfer takes when it moves a release-surface member.
- **Resolve both 2026-08-26 transfers** in `contracts/policies/repository-identity.yaml`.
  They map `opensoft/MedxFactory` to `MedxSoft/MedxFactory` and `opensoft/MedxEHR`
  to `MedxSoft/MedxEHR`. Check confirmation evidence. Retain exact completed
  rows, append only missing rows and stop on conflicts or duplicates. Verify
  the existing manifest digest before and after. Update it only when the
  policy bytes change.
- **Rename live references at realization** according to the integration scan.
  At `7ed23382f` only MedxFactory needs live edits. MedxEHR still needs its
  mapping. Leave canonical addresses and bare member names alone.
- **Re-cut the bundle** for the changed release members. Allocate the additive
  minor at integration per the versioning policy.

## What this deliberately does not change

The 2026-08-27 count in `.openspec.yaml` and the README describes `86b7ca3f4`,
the parent of proposal commit `6c2002aaa`. It had 30 former MedxFactory
references across 23 files, with 20 live in 15 and 10 protected in eight.
It had no former owner-qualified MedxEHR references. Six of those ten
protected occurrences survive. The four examples of an unrelated `GH_REPO`
value were in `scripts/ideation_dashboard/session_pr.py` and
`tests/ideation-dashboard/test_session_confinement.py`, both now absent.

The following counts use committed blobs at `7ed23382f`, excluding this packet
only. They agree with the review at `31550b3e4`. Repeat the classification at
integration. Counts alone cannot prove preservation.

| Former identity | Live | Frozen history | Existing lookup keys | Other exclusions | Total occurrences / distinct files |
| --- | ---: | ---: | ---: | ---: | ---: |
| `opensoft/MedxFactory` | 20 | 16 | 0 | 0 | 36 / 30 |
| `opensoft/MedxEHR` | 0 | 5 | 0 | 0 | 5 / 5 |

The 30 MedxFactory paths split into 14 live-only files, 15 history-only
files and one mixed file (`README.md`). All five MedxEHR paths carry only
history for that identity and also occur in the MedxFactory set. No match
belongs to another active change at this revision.

- Keep all archived packets and dated evidence intact. The archive accounts
  for nine MedxFactory occurrences and three MedxEHR occurrences, including
  the two original Hermes evidence files and later archives.
- Preserve the MedxFactory entry in `docs/decisions/0002-xfactory-aggregation-repo.md`,
  three tables under `specs/005-customer-subject-runtime/` and the dated
  inventory in `specs/030-realize-codexfactory-identity/research.md`.
- Preserve both names in the README OpenSpec transfer record and
  the policy authorship preamble (lines 31–32). These are historical text.
  Actual `transfers[].former` fields are lookup keys accounted for separately.

No schema, field name, `$id`, `contract_id`, `contract_schema_version`,
digest-identity rule, validator, check family or family numeral changes.
No file moves or changes name. No domain repository's `stack.yaml` changes.

## Capabilities

### Modified Capabilities

- `repository-identity`: canonical `<owner>/<repo>` identity for governed
  repositories, the published transfer mapping, the freeze on immutable and
  dated records, and the change class a transfer takes.

## Updated dependency, 2026-12-29

The earlier plan assumed this change would create the mapping. The ratified
`adopt-codexfactory-repository-identity` amendment created and registered it
first. The promoted `repository-identity` capability already owns transfers.
Keep its four existing requirements and add only the four distinct rules here.
Preserve the historical attribution in the promoted record for separate review.

## Impact

- **Affected specs:** `repository-identity` (existing capability with ADDED requirements only). No
  MODIFIED block against any promoted capability, and
  `release-surface-integrity` is CITED rather than restated or widened.
- **Affected contracts:** `contracts/policies/repository-identity.yaml` (zero to
  two additions), `contracts/manifest.yaml`, `contracts/CHANGELOG.md` and a new
  `contracts/releases/<bundle-tag>.digests.yaml` at the cut.
- **Affected fixtures and tests:** the regression inventory fixture, its three
  negative fixtures, the omnigent negative manifest fixture, the installation
  example, and `tests/hermes_runtime_contracts/test_domain_regression.py`.
- **Affected docs:** `docs/architecture.md`, `docs/workflow-contract.md`,
  `docs/terminology-and-repo-topology.md`, `docs/omnigent-constitution.md`,
  `docs/contract-versioning-policy.md`, `docs/xfactory-domain-factory-model.md`,
  `README.md` (live prose only, preserving the dated OpenSpec record).
- **Release evidence.** The original estimate of six omitted
  `docs/terminology-and-repo-topology.md` and `docs/xfactory-domain-factory-model.md`.
  The corrected intersection is eight non-editorial members for each of
  `contract-v2.0` and `contract-v4.9`. Neither inventory directly lists the
  policy. Verify its separate manifest registration and require zero drift
  after the cut (design § 5).

- **Operational rewiring: ALREADY DONE, OUTSIDE THIS CHANGE.** Git remotes, the
  aggregation `.gitmodules`, and `medx-roottruth-install`'s deploy manifests and
  pins (commit `d028336`) were rewired 2026-08-26. This proposal neither repeats
  nor governs that work; it records it as the reason the governed half is now
  the only half outstanding.

### Cross-repository follow-ons, named and out of scope

- **`installs/hermes-install` `config/negative/duplicate-domain-layer.manifest.yaml`**
  names the old owner in a negative fixture. That repository consumes
  openxFactory BY PIN and is unaffected until its pin bump, which is exactly the
  disposition `adopt-subject-tenant-domain-vocabulary` gave the same repository
  for the same reason. A separate act in that repository, at its next pin bump.
- **The four sibling DomainxFactory repositories** are untouched: they were not
  transferred, and their inventory rows keep their spelling.
- **No aggregation-level OpenSpec act is owed** for the submodule pointers; that
  is the operational pass already landed.
