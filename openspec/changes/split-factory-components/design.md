# Independent factory releases

## Context

At [the starting revision](https://github.com/opensoft/openXfactory/commit/19c49da80db290dcd3945565a39735c0dca748d1)
the reference stack declares contract-v4.9. The release inventories identify
files by path as well as bytes. A directory rename can require a release.

[The naming proposal](https://github.com/opensoft/openXfactory/pull/1392)
at `f4a2fefc4` places the Foundry under xMuscle. The separate
`define-foundry-orchestration` draft distinguishes a launcher from an agent
runtime. Keep worker identity and broker credentials with their own proposals.

## Goals / Non-Goals

A component author can ship an improvement, a parent can decide when to
adopt it and an operator can reproduce the previous selection. The pilot
exercises packaging and offline behavior only. The existing aggregation,
reference stack, domains and install repositories keep their current shapes.
No tenant migration, device action or operational cutover.

## Decisions

### Select the nearest assembly as the dependency owner

```text
xFactory                              existing aggregation
└── openXfactory                      contract publisher and reference stack
    ├── components/openXmind          management
    ├── components/openXmesh          communication and integration
    └── components/openXmuscle        execution capabilities
        └── components/openXfoundry   managed execution
```

Each row below represents three public repositories in `opensoft`.
Each root mounts its own specification at `spec/` and code at `code/`.

| Assembly | Specification | Implementation | First responsibility |
| --- | --- | --- | --- |
| openXfoundry | openXfoundry-spec | openXfoundry-code | Offline admission and evidence examples for managed attempts. Keep launcher and runtime replaceable. |
| openXmuscle | openXmuscle-spec | openXmuscle-code | Select the managed engine or an independently operated execution capability. Consume the Foundry through its assembly. |
| openXmesh | openXmesh-spec | openXmesh-code | Route requests, messages and evidence through versioned interfaces without conferring approval. |
| openXmind | openXmind-spec | openXmind-code | Coordinate teams, intent, review and decisions. Leave domain authority and provider operations with their owners. |

Keep shared interfaces, authority rules, reference fixtures, compatibility
windows and the contract bundle in openXfactory. Preserve its four existing
mounts. Existing owners retain approval, clearing, enforcement and enrollment.

A flat list of four siblings would let the parent select a Foundry that
xMuscle had never tested. A fourth leg would break the schema.
[The openXdox example](https://github.com/opensoft/openXdox/tree/9564d5d9462ffd1a3155d9177206368e5061efa8)
declares a referenced neutral product pin for openDox and has two gitlinks.
Here add a **separate dependency mount** to xMuscle and declare
`openXfoundry` in `neutral_product_pins`. Pass the nested path to
the shape validator with `--pin-source openXfoundry=components/openXfoundry`. Check the product gitlink,
destination and checkout separately because a referenced pin can resolve
elsewhere.

### Verify selections where they are made

1. Generate each new Triad with the same reviewed openRepoShape revision.
   Record the generator in its own shape pin. Leave openXfactory's
   existing openRepoShape consumption pin alone. Keep copied validators intact.
2. For each spec or code advance, change the gitlink, role pin with the new
   commit and tree digest, and every matching workflow reference together.
   Run the generated validators and component tests at the selected commits.
3. For each dependency commit the HTTPS identity, gitlink and
   `contracts/<lowercase-product>-pin.yaml` together. Use
   `kind: pinned_contract_manifest`, immutable commit, sorted-ls-tree-r-v1,
   and product manifest coverage for file digests and commit-only members.
   Verify checked-out HEAD equals the gitlink. Enforce human review for
   pins and gitlinks before admission.
4. Consume the approved contract release by exact source commit and inventory
   digest. Verify the required subset against that inventory. No submodule
   leads back to openXfactory. Apply the single-contract vendoring limit
   and the publication rules before exporting a consumption pin.
5. Review each public input for license, contents, fixtures, history and
   workflow permissions. Start from clean public scaffolds. Only synthetic
   inputs and aggregate verdicts cross the private boundary.

## Migration Plan

| Stage | Evidence required before advancing |
| --- | --- |
| Baseline | Inventory consumers and their pins. Check the first domain at its declared pin and compare the candidate separately. Resolve or explicitly disposition any differences. |
| Foundry | Confirm public names and election. Run public-only tests, shape checks and a fresh recursive checkout. Show a new code revision is inert until adopted and prove restore. |
| xMuscle | Mount exactly one Foundry assembly. Prove a missing mount fails even with a sibling clone. Exercise managed and independent paths and revert the complete product selection. |
| Reference stack | Review xMuscle admission first. Add xMesh, then xMind in separate reviewed changes with verified inputs, old-consumer checks and a restore test. Admit only edges expected at that stage. |
| Aggregation and domains | Advance xFactory separately after integration. Leave each domain at its selected contract until its owner authorizes a tested upgrade. Plan private restructuring separately. |

To restore a file-only release, revert the complete consuming commit on a
reviewed branch. Reinitialize recursively and repeat the pin, content and
consumer tests. Keep published tags and child revisions available. Stop on
an unreproducible checkout. A runtime or data migration additionally needs
its declared range, reversibility, runbook and live authority.

## Risks / Trade-offs

- Extra repositories increase review and CI work. Introduce one dependency
  at a time and reuse the generated leg gates.
- Published paths can break downstream users even when bytes match. Retain
  the ring and clearing validators and fixtures here. Copy approved adapters
  and examples first with source revision and path correspondence. Prove
  parity and replace links before applying the deprecation and release policy.
- A private domain may lag the reference stack. Record its baseline and
  candidate failures separately. Preserve historical specs and decisions.

## Open Questions

The [public scaffold record](review/qualification.md) identifies the approved
names and initial selections. Resolve any overlap with
the orchestration draft before selecting a runtime or moving a live owner.
A successful packaging rehearsal resolves neither.
