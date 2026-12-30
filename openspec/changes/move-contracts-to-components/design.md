# Moving contracts to the components

## Context

Measured at `8669fb599`, by resolving each schema's own ID, reading the imports and running each
checker with only its own family's files:

- **The contracts separate cleanly.** In the nine groups, one schema depends on a file that stays:
  the council definitions use `contracts/signed-execution-chain/digest-construction.schema.yaml`.
  No schema in one group depends on another group.
- **Most checkers do not.** Only the learning record checkers, the Hermes overlay checker and the
  avatar runtime check gave the same output alone. The others need shared contracts or shared code.
- **`scripts/hermes_runtime_validation/` is shared.** It also holds the file reader and the release
  tool for every contract. The council code, the intent checks and
  `scripts/validate-contract-release.py` import from it.
- **The checkers expect one folder.** Each looks for contracts beside its own folder. In a component,
  contracts are in one repository and checkers in another.
- **The component repositories are not ready.** They ask for a code owner's review but name no code
  owner, need no approvals and have no required checks.

Earlier families have moved out before. The eight openXwallet contracts were marked in one release
and removed in the next breaking one. The [existing rules](../../specs/neutral-product-pin/spec.md)
already cover that route, so this design reuses it.

## Goals / Non-Goals

Give each contract one home beside the code that implements it, without making consumers follow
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

### Keep one release for consumers

A consumer pins one openXfactory release today. If each component released contracts on its own,
every consumer would have to work out which versions fit together. So openXfactory publishes the
**tested set**: every contract file, its digest, and the exact commit that holds it.

The current release rules do not allow this. They take digests only from openXfactory's own commit
and refuse submodules as a source. They also cover few of these files: the last release inventory
lists none from the council, memory gateway, avatar or Omnigent groups. A separate change must
update those rules and register the files before the first move.

### Judge each family from outside

openXmind would hold the rules for reviews and intent, and also the code that those rules judge. A
single change could loosen both. The omniGate decision solved this with a minimum list of tests
kept in openXfactory. This change uses the same method.

A list of cases cannot see a deleted rule that no case covers. So the pull request that selects a
new version must also list every changed rule, schema and checker, and the owner approves any that
is weaker.

The earlier checker runs beside the new one, but it does not have the last word. Some checkers hold
a closed list and refuse every new entry, so a valid addition would never pass. The owner decides
those cases.

### Keep the old checkers runnable

The council checker already fails in a checkout without the components. If every moved checker did
the same, an ordinary upgrade would break consumers. So the old checker stays as a working copy
until the breaking release, and openXfactory's CI compares its results with the new one.

### Move in this order

| Step | Work | Settle first |
| --- | --- | --- |
| 1 | Separate the file reader, the release tool and the list of supported factories from the Hermes package. Register the shared code that checkers need. | Nothing |
| 2 | Update the release rules. Protect the component repositories. Build the checks. | Step 1 |
| 3 | Memory gateway, as the trial | Copies of the ontology contracts and their checker |
| 4 | Learning records | No copies. Their checkers already run alone. |
| 5 | Omnigent contracts | Copies of the ontology package, the standards list and its reader |
| 6 | Avatar | `qualify-avatar-live-voice` is still open and edits these specs. The checker also reads change history that stays here, and without it one check goes quiet. |
| 7 | Intent checks | A copy of the file reader. Its spec is still in the open change `add-standing-policy-compliance-contract`. |
| 8 | Review councils | Copies of the file reader and the signing code. The family is not in the manifest yet, and `renew-resolved-council-protocol` still holds its requirements inside the role rules. Requirements about record formats move, and requirements about who may decide stay. |
| 9 | Hermes contracts | The most ties: 35 other files here name it |

Every move from step 3 on also changes how its checkers find contracts. The proposal lists that
change, and the output must stay the same. Review the result of the trial before step 4.

When a spec leaves, the list of files that no automated approval can clear still names it. That list
is generated in another repository, so regenerate it as part of each move. Otherwise an advisory
check here turns red.

### Release breaking changes together

| Release | What happens | What a consumer does |
| --- | --- | --- |
| A normal release for each move | The component becomes the place to edit. Working copies stay at the old paths, marked as relocating. | Nothing |
| A breaking release that the owner chooses | The old copies go, for every family that has had a full normal release at both places | Updates its paths and includes the components in its checkout |

Each release that marks a family states a removal target, as the versioning policy requires. If that
release comes and the owner is not ready, the changelog restates the target, as it already does for
other old shapes.

If openXfactory also becomes a Triad, its own contract paths change too. Landing both in the same
breaking release means a consumer changes its paths once. This change names no version number,
because the constitution does not let a proposal reserve one.

Schema IDs do not change when a file moves. Anything that finds a schema by ID keeps working.

## Risks / Trade-offs

- **More steps for each change.** A contract change needs a component release and then a selection
  here. Today it is one pull request.
- **Work before the first move.** Steps 1 and 2 are needed even for the trial.
- **Two copies for a while.** A check compares them on every change, and only the component's copy
  may be edited.
- **A long middle period.** Others are editing the same repository. Each step must leave everything
  working, so the work can stop after any of them.
- **More for the owner to approve.** Every weaker rule needs a recorded decision. Most schemas here
  refuse unknown fields, so even a new optional field counts, because its input was refused before.
  Exempting such additions would mean fewer approvals, but a new field could then loosen a rule
  without the owner seeing it.

## Alternatives

- **Keep contracts here and move only behavior.** This needs none of these rules and was the first
  recommendation. The owner chose to prepare the full move.
- **Let each component release to consumers directly.** Simpler to publish, but every consumer
  would have to test the combinations.

## Open Questions

- Do avatar and the learning records belong in the proposed homes? Nothing ratified names one.
