# Moving contracts to the components

## Context

Measured at `8669fb599`, by resolving each schema's own ID and reading the imports:

- **The contracts separate cleanly.** In the nine groups, one schema depends on a file that stays:
  the council definitions use `contracts/signed-execution-chain/digest-construction.schema.yaml`.
  No schema in one group depends on another group.
- **The code does not.** `scripts/hermes_runtime_validation/` also holds the file reader and the
  release tool for every contract. The council code, the intent checks and
  `scripts/validate-contract-release.py` import from it.
- **Some checkers read shared files.** The Omnigent checker reads the ontology package and the
  standards list. The memory gateway checker reads the ontology.

Earlier families have moved out before. The eight openXwallet contracts were marked in one release
and removed in the next breaking one. The [existing rules](../../specs/neutral-product-pin/spec.md)
already cover that route, so this design reuses it.

## Goals / Non-Goals

Give each contract one home beside the code that implements it, without making factories follow
several releases. This change moves no file, creates no repository, cuts no release and changes no
approval right.

## Decisions

### Homes

| Group | Home | Reason |
| --- | --- | --- |
| Review councils, intent checks, Hermes | openXmind | They describe how decisions are made and recorded |
| Learning records | openXmind | Turning repeated work into software is a decision with a budget and consent |
| Memory gateway | openXmesh | It is one of xMesh's three paths |
| Avatar | openXmesh | It connects a person to the factory. The public contract and test runtime cannot live in the private client repository. |
| Omnigent contracts | openXmuscle | They describe workers and what they may do |
| Ring rules | omniGate | [Already ratified](../give-omnigate-its-own-triad/proposal.md) |
| Headless profile | Stays, except the parts already copied out | It tests several components together |

Contracts, examples and specs go in the component's spec repository. Checkers, tests and the avatar
test runtime go in its code repository.

`scripts/test-semantic-context.py` was counted with the learning records, but it tests the memory
gateway. It goes there.

### Keep one release for factories

A factory pins one openXfactory release today. If each component released contracts on its own,
every factory would have to work out which versions fit together.

So openXfactory publishes the **tested set**: its own shared contracts plus one exact version of
each component, with a digest for every file. The factory pins that one release, as now. This does
not break the component rules, because openXfactory already mounts the three components and reaches
the other two through xMuscle.

### Judge each family from outside

openXmind would hold the rules for reviews and intent, and also the code that those rules judge. A
single change could loosen both. The omniGate decision solved this with a minimum list of tests
kept in openXfactory. This change uses the same method for every family that moves.

Two more limits apply. A pull request that selects a new component version is judged by the checker
that was already selected. And moving a contract moves no approval right: merge rules, role
definitions and the owner's decisions stay where they are.

### Move in this order

| Step | Move | Settle first |
| --- | --- | --- |
| 1 | Separate the file reader and release tool from the Hermes package. They stay here. | Nothing |
| 2 | Memory gateway, as the trial | Nothing |
| 3 | Omnigent contracts | Copies of two shared files |
| 4 | Learning records | Nothing |
| 5 | Avatar | `qualify-avatar-live-voice` is still open and edits these specs |
| 6 | Intent checks | Step 1. Its spec is still in the open change `add-standing-policy-compliance-contract`. |
| 7 | Review councils | Step 1. A merge check uses them, so prove it with the old and new checker side by side. |
| 8 | Hermes contracts | Step 1. It has the most ties: 35 other files here name it. |

Review the result of the trial before step 3. The ring rules and the headless parts follow their own
ratified plans.

### Release everything breaking at once

| Release | What happens | What a factory does |
| --- | --- | --- |
| A normal release for each move | The component becomes the place to edit. An identical copy stays at the old path, marked as relocating. Old commands still work. | Nothing |
| `contract-v5.0` | All old copies go | Updates its paths and includes the components in its checkout |

The versioning policy already requires a full normal release with the mark before a removal. If
openXfactory also becomes a Triad, its own contract paths change too. Landing both in
`contract-v5.0` means each factory changes its paths once.

Schema IDs do not change when a file moves. Anything that finds a schema by ID keeps working.

## Risks / Trade-offs

- **More steps for each change.** A contract change needs a component release and then a selection
  here. Today it is one pull request.
- **Two copies for a while.** A check compares them on every change, and only the component's copy
  may be edited.
- **A long middle period.** Eight steps in one repository that others are also editing. Each step
  must leave everything working, so the work can stop after any of them.
- **Few users yet.** Two groups are used by one factory each. For those, moving gains order rather
  than speed.
- **Factories need the components in their checkout.** Most workflows that check out openXfactory do
  not ask for them today.

## Alternatives

- **Keep contracts here and move only behavior.** This needs no change to these rules and was the
  first recommendation. The owner chose to prepare the full move.
- **Let each component release to factories directly.** Simpler to publish, but every factory would
  have to test the combinations.

## Open Questions

- Do avatar and the learning records belong in the proposed homes? Nothing ratified names one.
- Who approves contract changes in the component repositories day to day? The owner approves
  loosening in any case.
