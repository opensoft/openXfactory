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
a newer tested version. Test it without the rest of the Foundry. Keep its code from growing into the
other parts.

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
| **openXfactory** | Shared rules, the caller API, the launcher contract, the reference examples, the shared stand-ins and the minimum list of tests |
| **Each factory** | Its own settings and its chosen Foundry selection, which includes one omniGate version |

A rule that only omniGate follows belongs in omniGate-spec. A rule that spans omniGate and
another part of the Foundry stays in openXfoundry-spec. A rule that something outside the
Foundry relies on stays in openXfactory.

### 3. Keep the boundary real

Separate repositories do not prevent tangled code by themselves. Two rules do that work.

- **Only omniGate reads or writes its database.** Other parts use its published interface.
- **The interface has a version.** openXfoundry tests a combination before it selects it.

Each component checks its own imports for this, because openXfoundry cannot see what its
parents import. openXfactory and openXmuscle use inner parts of the ring code today. So
omniGate-code publishes the ring rule reader as an interface, and both parents move to it.
The tests of the inner parts move with the code.

### 4. Use one omniGate for every factory

Factories run different work. The same steps still apply to all of it: check the job, pick
a machine, issue a permit and check the result. So a factory changes its settings, such as
its rings, worker profiles and limits. It does not keep a changed copy of the code. A need
that settings cannot meet becomes a change to omniGate that every factory can use.

A factory receives omniGate inside a Foundry selection that openXfoundry has tested. It
chooses when to move to a newer selection, not a separate omniGate version.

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

### 8. Let omniGate run alone for tests

omniGate decides and keeps records. It does not run the work itself, so everything around it
can be replaced in a test. A **stand-in** is a small fake that uses the same interface as
the real part.

| omniGate talks to | Stand-in in a test |
| --- | --- |
| The factory that asks for work | A caller that can also repeat, cancel and lose replies |
| Approvals, worker records, credential grants and machine leases | Answers that can be given, withdrawn, late or missing |
| The launcher | One that can fail, stay silent or report something false |
| The machine side | One that counts every start and every release of input |
| Time | A clock that the test controls |

The same release runs in a test and in real use. Only its settings differ. A separate test
build would prove little about the real one. A standalone pass says nothing about a real
launcher, a real machine or its isolation, so openXfoundry still tests the combination.

Running as a service is required from the first release that offers the service. The releases
before it hold only the ring rules, and those already run on their own.

### 9. Keep tests and real work apart with three modes

| Mode | Approvals and other services | Launcher and machine side | Keys |
| --- | --- | --- | --- |
| Standalone test | Stand-ins | Stand-ins | Made for this test |
| Combination test | Stand-ins, except the clock | The real programs, on disposable test machines without real input | Made for this test |
| Real work | Real | Real | Real |

The dangerous case is a mix: fake approvals in front of a real machine would let anything
run. omniGate therefore refuses to start with any mix that is not in this table.

**omniGate does not try to recognize a fake.** A fake could always look real enough. It
checks the reverse: every component must prove an identity that fits the mode. A test issues
identities for its own stand-ins and test machines, and they are worth nothing elsewhere. For
real work, the owner of that running copy approves the list of services, including the one
that enrolls machines. Machines need no approval on that list. Their lease is their proof, so
open rings keep their self-service admission.

**A machine is set up for one side only.** An enrolled machine never accepts the keys of a
test. A disposable test machine is never enrolled. A wrong mix would therefore need two
separate mistakes.

Two situations need a note. A combination test may use the real clock, because a real
launcher and machine do. Watching a real lane without starting anything, as the Foundry draft
plans, counts as real work. The ring rules have no modes, because they start nothing.

A **test attempt** in the Foundry draft is something else. There, omniGate runs in the mode
for real work, with real approvals, on a real machine. Only the evidence is still missing.

### 10. Keep the shared stand-ins and the minimum list in openXfactory

| Repository | Holds for testing |
| --- | --- |
| **openXfactory** | The shared stand-ins, the tests of the shared contracts and the minimum list of tests for omniGate |
| **omniGate-code** | The test kit: omniGate's own tests, the program that runs them and the deliberately broken versions |
| **openXfoundry** | The tests of the combination |

The Foundry draft in [pull request 1404](https://github.com/opensoft/openXfactory/pull/1404)
already plans the shared stand-ins, including fake agent runtimes that omniGate never talks
to. openXfactory needs them to test a contract before any omniGate release can use it. If
they lived in omniGate-code, each side would have to wait for the other.

**The minimum list stops a release from lowering its own bar.** A release brings its own
tests. If it also decided which tests are required, one change could break a safety rule and
remove the test that would catch it. Changing the list is a reviewed change in openXfactory.
A release may always have more tests than the list.

A name alone is not enough, because a release could keep the name and empty the test. So the
list also fixes what a case does:

| Kind of case | What the list fixes |
| --- | --- |
| Ring rules | The digest of the input and of the expected decision. The [shared examples](../../../scripts/omnigate_rings/data/cases/index.json) already record both. |
| Service | The digest of its settings and steps, the answer omniGate must give, and how many starts, input releases and forbidden attempts the stand-ins must see. For a reused permit, that is one start and one refused second use. |

Counts alone would miss some tests. When omniGate must refuse to start, no stand-in sees
anything, and a test that never tried would look the same.

The list also says which groups apply. A release that can start as a service must pass every
service group on the list. It cannot call one of them not applicable.

**The deliberately broken versions show that the tests can fail.** Each one breaks one rule
and names the case that must notice. The release record lists them with their own identity.
The broken version for the three modes accepts a component from another test, because no
broken version may start real work.

A factory's own QA system can run all this. It starts a released version, compares the
result with the minimum list and keeps the record. It needs no copy of omniGate's code.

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
| Keep the shared stand-ins in omniGate-code | openXfactory could not test a new contract until omniGate had stand-ins for it, and omniGate could not use the contract before it was tested. |
| A single repository | One step fewer. It would mix requirements with code, unlike the other components. |
| Test omniGate only as part of openXfoundry | Every test would need a launcher and a machine, and a failure would not show which part caused it. |
| A private repository | Public parents could no longer be checked out or tested without a key. |
| Select omniGate from openXmuscle, beside openXfoundry | openXmuscle could then pair versions that openXfoundry never tested together. |

## Migration Plan

| Stage | Done when |
| --- | --- |
| 1. Create the Triad | The owner has approved the three public names. The generated checks pass in a fresh checkout. |
| 2. Copy the ring rules | omniGate-code gives the same results as openXfoundry-code, with zero differences. The source of each file is recorded. The ring rule reader is published as an interface. The release has a test kit and passes the minimum list. |
| 3. Select it in openXfoundry | The pin, digest and tests pass. The old copy in openXfoundry-code is frozen. |
| 4. Update openXmuscle | Its check accepts exactly this one extra component. Its tests use the published reader. |
| 5. Update openXfactory | The same, for its component check. Its ring code imports use the published reader. |
| 6. Remove the old copy | Nothing selected still imports it. The `managed-attempts` rule moves to omniGate-spec in the same step. |
| 7. Move omniGate's other rules | Both Foundry drafts are ratified. Each rule has one home. |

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
| A stand-in behaves differently from the real part | Both use the same published interface and the same contract tests. openXfoundry still tests the real combination. |
| Test settings reach real use | Three fixed modes. omniGate refuses any other mix, and real machines refuse test permits. |
| A release drops or empties the test that would catch its mistake | The minimum list is kept outside the release and fixes what each case does. |
| Private details reach a public repository | Start from public code only, and review anything else before it moves. |
| openXfoundry is left with little of its own code | Expected. Its job becomes the tested combination. |

## Open Questions

| Question | Suggested answer |
| --- | --- |
| Where does the machine-side program's code live? | Outside this change. Decide before the first real combination test. |
| Does the ring application for device owners belong in omniGate? | No. It is a client of omniGate. Its present owner keeps it. |
