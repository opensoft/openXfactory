# Shared xFactory terminology decision

Status: record
Kind: governance
Recorded: 2026-12-27 UTC

Brett Heap approved ratification of [centralize-product-naming](../proposal.md)
and adoption in existing openXfactory guides. The
[reviewed draft](https://github.com/opensoft/openXfactory/tree/1c5981e2048725ae22354114b283004b4e0e2696/openspec/changes/centralize-product-naming)
and [illustrated reference](https://github.com/opensoft/openXfactory/blob/1c5981e2048725ae22354114b283004b4e0e2696/docs/product-naming-and-terminology.md)
are preserved together in the parent commit of the ratification.

The [naming decision](../proposal.md#naming-decision) selected the Foundry
under xMuscle. This separate decision ratifies the proposal, its five
requirements and the use of [one reference](../../../../docs/product-naming-and-terminology.md)
across guides. Interlock remains proposed. The approval concerns terminology.
It confers no operational authority and does not substitute for Forman
review, independent GitHub approval or passing checks.

## Scenario review

The ten [scenarios](../specs/product-naming/spec.md) were checked against
the reviewed draft. These are documentation checks. They make no claim
about device enrollment or live execution.

| Scenario | Disposition and evidence |
| --- | --- |
| Find a term from the repository entrance | Pass. The README links to the reference, leadership and platform sections. |
| A guide or diagram conflicts with the reference | Pass. The change rule requires one definition and matching diagrams. Historical terms remain searchable. |
| Explain the architecture | Pass. The overview nests the Foundry inside xMuscle. The domain diagram shows separate workloads using shared capacity. |
| Interpret an earlier naming proposal | Pass. The superseded suggestion and the pending Interlock name are distinguished from the current platform name. |
| Describe the participants in a review | Pass. The leadership table distinguishes Forman, Formen and xMind. The engineering roster maps PM, CPL and LE to the three teams. |
| Different subjects share a tenant | Pass. The two-project example allows separate Subject leads and shared Tenant and Domain leads. |
| Describe a worker assignment | Pass. The Foundry diagram follows admission, assignment, execution and the evidence returned to xMesh. Enrollment alone grants no job. |
| Connect an external system | Pass. The connections diagram and GitHub example retain the external system's enforcement authority. |
| Compare a Dreamer and a Simulator | Pass. The worker diagram and [archetype vocabulary](../../../specs/omnigent-domain-overlay/spec.md#requirement-neutral-worker-archetype-vocabulary) distinguish generation and verification from review and action. |
| Run the same simulation in two environments | Pass. Both use xMuscle. Only execution managed by the Foundry consumes Foundry capacity. |

## Compatibility and adjacent work

The [layer vocabulary](../../../../contracts/policies/layer-vocabulary.yaml)
remains authoritative for machine keys and provider labels. The
[omniWorker naming record](../../../../docs/omniworker-naming.md)
still names the worker-host product. The reference distinguishes that
product from a worker in an assignment and the computer hosting it.

- [PR #1378](https://github.com/opensoft/openXfactory/pull/1378) suggested
  naming the entire execution layer after the gateway. Apply the ratified
  distinction between xMuscle, the Foundry and omniGate when reconciling it.
- [PR #1390](https://github.com/opensoft/openXfactory/pull/1390) concerns
  collaboration tools. The connection examples confer no messaging authority.
- [PR #1391](https://github.com/opensoft/openXfactory/pull/1391) concerns
  machine classification. Ownership, administration and trust rules stay
  outside this terminology decision.

The topology guide and domain factory model are release inventory members.
Their next release-managed revisions should link to the shared reference
under the [versioning policy](../../../../docs/contract-versioning-policy.md#release-digest-inventory).
Preserve released bytes, identifiers, historical records and domain-owned
aliases. No change to another proposal or repository is included.
