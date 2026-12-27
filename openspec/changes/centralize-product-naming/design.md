## Context

The [proposal](proposal.md) reconciles naming across the family. The
[layer vocabulary](../../specs/layer-vocabulary/spec.md), [authority model](../../../docs/roles-and-authority.md)
and [worker contract](../../specs/omnigent-domain-overlay/spec.md) already
define the technical responsibilities. A reader needs to find the right
word without having to reconstruct the architecture from those records.

## Goals / Non-Goals

**Goals**

- Provide one durable link for names, meanings, status and diagrams.
- Make it possible to classify both a worker and the platform running it.
- Preserve the meaning of older documents and the exact bytes of released keys.

**Non-goals**

- Adopting Interlock, changing a UI or renaming a repository.
- Adding worker classes, changing staffing, activating a node or granting access.
- Modifying a contract release, the assembly or a domain repository.

## Decisions

### Keep the vocabulary and its diagrams together

[Product naming and terminology](../../../docs/product-naming-and-terminology.md)
owns shared human-readable terms. This change's specification governs how
to maintain them. Other guides link to the relevant section. A second
glossary or separately maintained diagram would require two edits each
time a term changed. Keep the five diagrams as Mermaid source beside
their textual explanations so readers can use either representation.

| View | Question it answers |
| --- | --- |
| [Architecture](../../../docs/product-naming-and-terminology.md#the-three-parts) | Which part manages, which connects and which executes? |
| [Domain factories](../../../docs/product-naming-and-terminology.md#family-and-factories) | How can independent domains share execution capacity? |
| [Connections](../../../docs/product-naming-and-terminology.md#mesh-and-its-contracts) | Which participants use xMesh, and who retains authority? |
| [Foundry](../../../docs/product-naming-and-terminology.md#the-foundry) | How does approved work reach an eligible worker and return evidence? |
| [Worker roles](../../../docs/product-naming-and-terminology.md#worker-roles) | What do generators, verifiers and the other archetypes contribute? |

### Classify responsibility and execution separately

The [owner's naming decision](proposal.md#naming-decision) places the Foundry
within xMuscle. Equating the two would make a domain's worker vocabulary
depend on where a task happens to run. The same Simulator role can use
managed capacity or an independently operated engine. Classify by function
first, then identify who manages the execution. A connector alone gives
neither platform membership nor permission to run.

Keep Interlock explicitly proposed. The status of each name is independent
of the [document lifecycle](../../../docs/document-lifecycle.md). Preserve
the original suggestion for historical lookup and record subsequent
decisions with dates, evidence and reasons.

### Name leaders and workers in context

The [leadership table](../../../docs/product-naming-and-terminology.md#mind-and-its-leaders)
ties a Forman to a team and the Formen to a subject, tenant and domain.
It allows projects to share management teams as the [runtime model](../../../contracts/hermes-runtime/README.md#neutral-model)
permits. Domain-specific professional titles remain with the domain.

Describe the host as an omniNode. In a job description, identify the
individual omniWorker. In deployment descriptions, distinguish the
omniWorker Host Manager from its workers. Keep the [ratified product name](../../../docs/omniworker-naming.md)
in installer and release records. This makes it possible to describe
several workers on one node without changing an existing machine key.

### Preserve technical and historical records

| Surface | Treatment |
| --- | --- |
| README, architecture guide and party ladder | Link to the reference. Reconcile the older whole-stack sense of Formen in current prose on adoption. Preserve linked anchors. |
| [Topology guide](../../../docs/terminology-and-repo-topology.md) and [domain factory model](../../../docs/xfactory-domain-factory-model.md) | Route physical edits to these release members through the [versioning policy](../../../docs/contract-versioning-policy.md#release-digest-inventory). |
| [omniWorker](../../../docs/omniworker-naming.md) and [openXdox](../../../docs/openxdox-naming.md) decisions | Preserve ratified records, machine spellings and amendments. |
| Assembly, domain guides and dashboards | Offer the upstream link for separately owned adoption. Retain historical spellings in citations, compatibility fields and pinned releases. |

## Risks / Trade-offs

- **The draft could look ratified.** Keep the draft label and the dated
  owner direction visible separately until the exact revision is ratified.
- **A diagram could imply access or readiness.** Label examples, trace
  both directions of the exchange and check the prose against the diagram.
- **Broad replacements could break consumers.** Compare changed paths with
  the release inventory and check links before and after archival.

## Migration Plan

1. Compare the terminology, five diagrams and scenarios with the current
   records. Resolve any conflict affecting a technical contract with its owner.
2. On ratification, cite the approval and reconcile current guides with the
   same reference. Preserve historical usage and document release-managed edits.
3. Verify links and visual rendering. On archival, update active change
   links and check review coverage for the promoted specification. Claim
   standard status only once the promoted specification backs the page.
4. If a term changes again, record the superseding decision and reason.
   To reverse a change, restore the previous wording and diagrams together
   and keep the decision history accessible.
