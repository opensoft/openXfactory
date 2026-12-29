## Context

The [ratified layout](../split-factory-components/design.md) puts the Foundry in
openXfoundry, which only openXmuscle selects. It names no separate home for omniGate.

All the Python code in openXfoundry-code today came from openXfactory's ring rules. Those
rules decide membership, limits, reservations and attempts, which are omniGate's work. The
other parts of the Foundry are elsewhere. [openBot](https://github.com/opensoft/openBot)
already has its own repositories.

**Names used here.** A **Triad** is a main repository with a `-spec` and a `-code`
repository inside it. To **select** a component is to mount it at an exact commit and
record its digest. A **launcher** gets one job onto a machine. The **machine side** is the
program on each machine that collects a permit and starts the work.

## Goals / Non-Goals

**Goals.** Develop and release omniGate on its own. Let each factory choose when to move to
a new version. Keep its code from growing into the rest of the Foundry.

**Outside this change.** Building the omniGate service, choosing a runtime, deploying
anything, and the rules omniGate follows. The Foundry drafts own those rules.

## Decisions

### 1. Place omniGate under openXfoundry

```text
openXfactory                          contracts and reference stack
└── components/openXmuscle            execution capabilities
    └── components/openXfoundry       the tested Foundry combination
        └── components/omniGate       placement, permits and attempt records
            ├── spec                  omniGate-spec
            └── code                  omniGate-code
```

Only openXfoundry selects omniGate. If a parent higher up could select it too, one factory
could end up with two versions of the service that decides where work runs.

### 2. Give each repository one job

| Repository | Holds |
| --- | --- |
| **omniGate** | Ring and device checks, placement, capacity, permits and attempt records |
| **openXfoundry** | Which versions of omniGate, the launcher and the machine side work together, and the tests that prove it |
| **openXfactory** | Shared rules, the caller API, the launcher contract and the reference examples |
| **Each factory** | Its own settings and its chosen version |

A rule that only omniGate follows belongs in omniGate-spec. A rule that spans omniGate and
another part of the Foundry stays in openXfoundry-spec. A rule that something outside the
Foundry relies on stays in openXfactory.

### 3. Keep the boundary real

Separate repositories do not prevent tangled code by themselves. Two rules do that work.

- **Only omniGate reads or writes its database.** Other parts use its published interface.
- **The interface has a version.** openXfoundry tests a combination before it selects it.

### 4. Use one omniGate for every factory

Factories run different work. The same steps still apply to all of it: check the job, pick
a machine, issue a permit and check the result. So a factory changes its settings, such as
its rings, worker profiles and limits. It does not keep a changed copy of the code. A need
that settings cannot meet becomes a change to omniGate that every factory can use.

A factory may run its own copy of the service. Factories that share one running copy also
share its version. A factory that must stay on a tested version for longer therefore needs
its own copy.

### 5. Number the releases

Each omniGate release has a version number and a list of changes. A consumer still records
the exact commit and digest, because a version label can be moved and a commit cannot.

### 6. Publish the code and keep live settings private

The [ratified rules](../split-factory-components/specs/factory-component-assembly/spec.md)
let anyone test a public component without a private key. A private omniGate would break
that for every parent. Live settings, membership records, machine details and keys stay
out of these repositories.

Publishing is hard to undo. The Triad therefore starts with the ring rules, which are
already public. Code from a private repository moves only after its own review of contents,
history and license.

### 7. Keep the name

`omniGate` stays as it is. Products selected this way are usually named `open…`. The pinned
naming check accepts `omniGate`, `omniGate-spec` and `omniGate-code` as a Triad, and the
selection check accepts `omniGate` as a product. No naming rule has to change.

## Rehearsal

On December 29, 2026 a local copy was built with the Triad generator that the other
components used. It used throwaway folders in place of GitHub and created no repository.
The [record](review/rehearsal.md) has the details.

| Check | Result |
| --- | --- |
| omniGate Triad on its own | Passed |
| openXfoundry with omniGate selected | Passed, digest included |
| openXmuscle selecting that openXfoundry | Refused, as expected before its check is updated |

## Alternatives considered

| Alternative | Why not |
| --- | --- |
| Keep omniGate in openXfoundry | Fewer steps for each change. Splitting a working service later would cost far more. |
| Keep it there behind a strict boundary | This depends on every contributor respecting a check. Separate repositories hold without that. |
| A single repository | One step fewer. It would mix requirements with code, unlike the other components. |
| A private repository | Public parents could no longer be checked out or tested without a key. |
| Select omniGate from openXmuscle, beside openXfoundry | openXmuscle could then pair versions that openXfoundry never tested together. |

## Migration Plan

| Stage | Done when |
| --- | --- |
| 1. Create the Triad | The owner has approved the three public names. The generated checks pass in a fresh checkout. |
| 2. Copy the ring rules | omniGate-code gives the same results as openXfoundry-code, with zero differences. The source of each file is recorded. |
| 3. Select it in openXfoundry | The pin, digest and tests pass. The old copy in openXfoundry-code is frozen. |
| 4. Update openXmuscle | Its check accepts exactly this one extra component. Its tests use the new location. |
| 5. Update openXfactory | The same, for its component check and its ring code imports. |
| 6. Remove the old copy | Nothing selected still imports it. |
| 7. Move omniGate's own rules | Both Foundry drafts are ratified. Each rule has one home. |

The copy stays until stage 6 because openXmuscle and openXfactory both check that the ring
code comes from openXfoundry's folder. Removing it earlier would break them.

**Going back.** Each stage is a separate reviewed change, so reverting that change restores
the previous selection. After stage 6, going back also means restoring the old copy.

## Risks / Trade-offs

| Risk | Response |
| --- | --- |
| One change now needs work in two repositories | Agree on the interface first. Keep an old and a new version working together during a change. |
| Two copies of the ring rules drift apart during the move | Freeze the old copy and compare the results until it is removed. |
| Each change takes one more selection step | Accept it. Batch small omniGate changes into one release. |
| Private details reach a public repository | Start from public code only, and review anything else before it moves. |
| openXfoundry is left with little of its own code | Expected. Its job becomes the tested combination. |

## Open Questions

| Question | Suggested answer |
| --- | --- |
| Where does the machine-side program's code live? | Outside this change. Decide before the first real combination test. |
| Does the ring application for device owners belong in omniGate? | No. It is a client of omniGate. Its present owner keeps it. |
