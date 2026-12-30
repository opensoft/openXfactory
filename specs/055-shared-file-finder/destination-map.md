# Where openXfactory's files go

Status: draft
Kind: plan

Draft for owner review. It approves no move, repository, pin change or release. Measured at
`8669fb599`.

## Result

On 2026-12-29 the owner chose to prepare moving all nine groups, contracts included. The
[rule changes](../../openspec/changes/move-contracts-to-components/proposal.md) that allow it were
[ratified on 2026-12-30](../../openspec/changes/move-contracts-to-components/review/ratification.md).
Nothing has moved, and each move still needs its own approval.

About 1,100 files in seven groups can move. The other two groups stay mostly here, because they
test the components from outside.

## Groups that move

"Files" counts contracts, examples, canonical specs, scripts and tests. "Finder" counts Python
files that would need a path fix in a split. "Named here" counts other files in this repository
that mention the group. "Factories" counts how many of the five domain factories checked mention it
outside their documents.

| Group | New home | Files | Finder | Named here | Factories |
| --- | --- | --- | --- | --- | --- |
| Memory gateway | openXmesh | 49 | 3 | 16 | 3 |
| Learning records | openXmind | 94 | 4 | 15 | 4 |
| Omnigent contracts | openXmuscle | 26 | 2 | 9 | 4 |
| Avatar | openXmesh | 174 | 8 | 30 | 2 |
| Intent checks | openXmind | 75 | 17 | 2 | 1 |
| Review councils | openXmind | 382 | 2 | 7 | 1 |
| Hermes contracts | openXmind | 306 | 15 | 35 | 3 |
| **Total** | | **1,106** | **51** | | |

"Learning records" are the crystallizer, capability steward, pattern ledger and derived models. The
rows are in the proposed order of moves. The Hermes count includes a few files that stay, because
several components use them.

## Groups that stay mostly here

| Group | Files | Finder | What leaves | What stays |
| --- | --- | --- | --- | --- |
| Ring rules | 246 | 5 | At most 41 files, mainly tests of the inner parts, under the [omniGate sequence](../../openspec/changes/give-omnigate-its-own-triad/tasks.md) | The shared examples that judge omniGate |
| Headless profile | 97 | 7 | Worker, tracking and routing code, already copied out | The test of all components together |

## Groups that stay

| Group | Python files | Finder |
| --- | --- | --- |
| Trust, identity and consent | 56 | 42 |
| Document checks and ideation | 212 | 42 |
| Repository, pin and release checks | 90 | 33 |
| Domain factory tools | 25 | 10 |
| Component assembly | 7 | 6 |
| Clearing | 17 | 5 |
| Domain ontology | 6 | 2 |
| Worker enrollment | 1 | 1 |
| **Total** | **414** | **141** |

Change history under `openspec/changes/` and `specs/` stays with openXfactory. openXfoundry gets no
group from this list. Its managed-run code came from the ring rules, which now belong to omniGate.

Files were grouped by name, then checked against the ratified specs, the schema IDs and the
imports. Individual files were not all read, so review each group again before it moves.

## Order

1. Review and ratify the rule changes. Done on 2026-12-30.
2. Finish the ring rule sequence, which is already ratified. Move the worker execution rules to
   openXmuscle-spec once its draft transfer plan is approved.
3. Separate the shared file reader and release tool from the Hermes package, update the release
   rules, and protect the component repositories. Every move needs this.
4. Fix the areas that stay, using the [finder plan](plan.md). This can run beside steps 2 and 3.
5. Move the memory gateway as a trial, then decide whether to continue in the order above.
6. Propose the Triad shape for openXfactory, and move its code and specs out in one step.
7. Remove the old locations in one breaking release, together with step 6. Each consumer then
   changes its paths once, when its owner chooses to upgrade.

`openXfactory-code` can be created earlier if it holds only the new Records library.

## Overlapping proposals

Settle these before moving the related group:

- [#1404](https://github.com/opensoft/openXfactory/pull/1404) covers the Foundry and its workers.
- [#1392](https://github.com/opensoft/openXfactory/pull/1392) covers the shared names.
- [#1389](https://github.com/opensoft/openXfactory/pull/1389) covers enrollment by ring.
- [`qualify-avatar-live-voice`](../../openspec/changes/qualify-avatar-live-voice/proposal.md) still
  edits the avatar specs.
