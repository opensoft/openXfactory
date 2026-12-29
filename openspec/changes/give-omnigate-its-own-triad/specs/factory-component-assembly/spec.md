## MODIFIED Requirements

### Requirement: Component roots form a directed dependency tree

The reference stack SHALL consume xMind, xMesh and xMuscle through their
public assembly roots. xMuscle SHALL consume the Foundry through its public
assembly root as a neutral product dependency. The Foundry SHALL consume omniGate
through its public assembly root as a product dependency. Each root SHALL declare exactly
one assembly, one spec leg and one code leg. Validation SHALL reject missing
required edges for the declared stage, duplicate ownership of an edge,
cross-links between siblings, direct consumption of a foreign leg, and cycles.

**Modified over `split-factory-components`'s addition by give-omnigate-its-own-triad (2026-12-29):** — that ratified change adds this requirement and has not been archived. This block keeps all of its text and adds omniGate as a component that only the Foundry selects.

#### Scenario: A developer checks out the complete factory
- **WHEN** the developer checks out the completed stack recursively at a recorded revision
- **THEN** each component resolves to the selected assembly and its two pinned legs
- **AND** the only route to the Foundry in this graph passes through xMuscle
- **AND** the only route to omniGate passes through the Foundry

#### Scenario: A second Foundry selection appears
- **WHEN** a change adds a direct Foundry pin to the reference stack or makes the Foundry depend on its parent assembly
- **THEN** validation refuses the topology and identifies the offending edge

#### Scenario: A second omniGate selection appears
- **WHEN** a change makes anything other than the Foundry mount omniGate as a component, including a domain factory, or makes omniGate depend on the Foundry
- **THEN** validation refuses the topology and identifies the offending edge

#### Scenario: A parent has not been updated yet
- **WHEN** a parent selects a Foundry revision that contains omniGate before the parent's own check accepts it
- **THEN** the parent refuses the new selection and keeps its last accepted one

## ADDED Requirements

### Requirement: omniGate meets the rest of the Foundry at a versioned interface

omniGate SHALL be the only component that reads or writes its own records. Every other
component SHALL use an interface that omniGate or the shared contracts publish, and SHALL
check its own code for this. omniGate SHALL publish its ring rule reader as such an
interface. Each parent that uses the ring rules SHALL move to that published reader before
the old copy leaves the Foundry.

Each omniGate release SHALL carry a version number and a list of changes, and SHALL state any
change that an existing user must react to. A parent SHALL record the exact commit and digest
and SHALL NOT rely on the version number alone.

The Foundry SHALL select only a release that passed its tests against the newest
[minimum list](#requirement-a-release-cannot-lower-its-own-bar). From the first release that
offers the service, the Foundry SHALL also test omniGate together with the launcher and the
machine-side version that it selects. A release **offers the service** when it can start as
one. Running a release only to test it is not a selection.

#### Scenario: Another component reads the records directly
- **WHEN** a component opens omniGate's database or imports code that omniGate does not publish as an interface
- **THEN** that component's own check fails and no parent selects it

#### Scenario: A parent still uses the old ring rule copy
- **WHEN** a parent has not moved to the published ring rule reader
- **THEN** the old copy stays in the Foundry until it has

#### Scenario: The first release holds only the ring rules
- **WHEN** the Foundry considers a release that does not offer the service yet
- **THEN** a pass against the newest minimum list is enough, and no launcher or machine side is needed

#### Scenario: A release changes the interface
- **WHEN** a new omniGate release no longer supports the selected launcher or machine side
- **THEN** its list of changes says so
- **AND** the Foundry keeps the previous version until it has a tested combination

#### Scenario: A version label is moved
- **WHEN** a version number points to a different commit than the one a parent recorded
- **THEN** the parent keeps using its recorded commit and digest

### Requirement: Every factory uses the same omniGate code

Domain factories SHALL use released omniGate code without changing it. A factory SHALL
express its own needs through settings. Those settings SHALL NOT weaken a shared rule. When
settings cannot express a need, the need SHALL become a proposed change to omniGate. A
factory receives omniGate inside a tested Foundry selection. Each factory SHALL choose when
to move to a newer selection. Real factory settings, membership records, machine details and
keys SHALL stay out of omniGate's public repositories. Made-up examples MAY be published.

#### Scenario: One factory stays on an earlier version
- **WHEN** one factory moves to a Foundry selection with a new omniGate release and another keeps its tested selection, each with its own running copy
- **THEN** both continue to work with their own selection

#### Scenario: A factory needs different behavior
- **WHEN** a factory needs behavior that its settings cannot express
- **THEN** the change is proposed for omniGate itself
- **AND** the factory does not run its own altered copy

#### Scenario: A factory setting would allow more
- **WHEN** a factory's setting would allow work that a shared rule refuses
- **THEN** omniGate refuses the work

### Requirement: omniGate passes its tests without the Foundry

omniGate SHALL pass its own tests without the Foundry, a launcher, a real machine, a
production identity, a private key from outside the test or a connection outside the test
environment. From the first release that offers the service, omniGate SHALL also start as a
service under those conditions. In such a **standalone test**, a stand-in SHALL take the
place of every component and service that omniGate talks to, through the same interface that
the real one uses. A standalone test SHALL use the same omniGate release as real work. Only
settings SHALL differ. A pass SHALL count as evidence about that omniGate release alone. It
SHALL NOT replace the Foundry's test of the combination that it selects.

#### Scenario: A developer tests omniGate alone
- **WHEN** a developer starts omniGate and its stand-ins from a public checkout, with no key and no outside connection
- **THEN** a made-up job goes from request to recorded result
- **AND** no real work starts, and the records stay apart from real ones

#### Scenario: A release without the service is tested alone
- **WHEN** a release holds only the ring rules
- **THEN** its ring rule tests pass under the same conditions, and starting as a service is not required

#### Scenario: A test does not finish
- **WHEN** a required test is skipped, interrupted or gives no result
- **THEN** the standalone test does not pass

#### Scenario: A release passes alone and fails in the combination
- **WHEN** an omniGate release passes its standalone test and fails with the selected launcher or machine side
- **THEN** the Foundry does not select that release

### Requirement: A test never starts real work

From the first release that offers the service, omniGate SHALL run in exactly one of three
modes. The mode SHALL be set at start, SHALL NOT change while omniGate runs and SHALL appear
in every permit and record.

- **Standalone test:** every component around omniGate is a stand-in.
- **Combination test:** the launcher and the machine side are the real programs under test. They run only on disposable test machines that hold no real input. Every other component is a stand-in, except that the real clock MAY be used.
- **Real work:** no component is a stand-in. Watching real work without starting any also belongs here.

In every mode omniGate SHALL accept only components with an identity that is valid for that
mode. In a test mode, that identity SHALL be issued for that one test. In real work, each
service that omniGate relies on, including the one that enrolls machines, SHALL be on a list
of approved services. Whoever owns that running copy of omniGate SHALL approve the list, and
omniGate SHALL NOT change it. A machine SHALL prove itself with a current lease, or with
another proof that the shared rules accept, from the approved enrollment service. This does
not change who may join a ring. No component SHALL hold both kinds of identity. omniGate SHALL refuse to start while its settings
name a component whose identity does not fit the mode, and SHALL NOT use an answer from one.

In both test modes omniGate SHALL create its own signing keys for that test and SHALL refuse
a key supplied from outside. A disposable test machine SHALL be set up for one test, SHALL
trust only the keys of that test and SHALL never be enrolled for real work. An enrolled
machine SHALL never accept the keys of a test. A real machine side and an omniGate that runs
real work SHALL refuse a permit from a test mode and a permit whose key they do not trust.

#### Scenario: Fake approvals meet a real machine
- **WHEN** the settings combine a stand-in for approvals with an enrolled machine
- **THEN** omniGate refuses to start, because that machine has no identity from this test, and names the setting
- **AND** that machine would refuse a permit from this omniGate

#### Scenario: A test names a real service
- **WHEN** the settings for a test name the real service for approvals or credentials
- **THEN** omniGate refuses to start and names the setting

#### Scenario: A stand-in is left in the settings for real work
- **WHEN** omniGate is started for real work and its settings name a stand-in
- **THEN** omniGate refuses to start and names the setting

#### Scenario: A volunteer's machine joins an open ring
- **WHEN** a machine has a current lease from the approved enrollment service and its owner has joined an open ring under that ring's terms
- **THEN** omniGate accepts the machine's identity without a separate approval of that machine

#### Scenario: A component with the wrong identity answers
- **WHEN** a component whose identity does not fit the mode answers while omniGate runs
- **THEN** omniGate does not use the answer, and nothing starts because of it

#### Scenario: A test is given a real key
- **WHEN** the settings for a test supply a signing key from outside the test
- **THEN** omniGate refuses to start

#### Scenario: Someone gives an enrolled machine the keys of a test
- **WHEN** a test's keys are offered to a machine that is enrolled for real work
- **THEN** the machine does not accept them and starts nothing for that test

#### Scenario: A test permit reaches a real machine
- **WHEN** a permit from either test mode is presented to a real machine side or to an omniGate that runs real work
- **THEN** it is refused, no input is released and nothing starts

### Requirement: A release cannot lower its own bar

openXfactory SHALL publish the shared stand-ins and a **minimum list** of test cases for
omniGate, apart from any omniGate release. The list SHALL assign each case to a group, and
each group either to every release or to every release that offers the service. It SHALL fix
what each case does, not only its name:

- **A ring rule case** has the digests of its input and of its expected decision.
- **A service case** has the digest of its settings and steps, the answer that omniGate must give, and the exact number of starts, of input releases and of forbidden attempts that the stand-ins must see.

A release SHALL pass only against the newest minimum list for the contract version that it
uses, never against a copy inside the release. When the list changes, the Foundry SHALL judge
its selected release again. If that release fails, the Foundry SHALL publish the result, and
no parent SHALL newly select it. omniGate's own repositories SHALL hold the tests that concern
omniGate alone. They SHALL use the shared stand-ins as a published package at an exact
version, and SHALL NOT mount openXfactory.

Each omniGate release, including one that holds only the ring rules, SHALL publish its
commit, the digest of what runs, its test kit, the list of its test cases and its result
format. The test kit SHALL include a deliberately broken version for each group and SHALL
name the case that must catch it. The release record SHALL list each broken version with its
own identity and digest. A broken version of the service SHALL refuse settings for real work.

#### Scenario: A release drops a required test
- **WHEN** a release removes a case from its tests and from its own list, and the minimum list still has that case
- **THEN** the release does not pass and the missing case is named

#### Scenario: A release empties a required test
- **WHEN** a release keeps the case for a reused permit but no longer presents the permit a second time
- **THEN** the stand-ins see fewer forbidden attempts than the list requires, and the release does not pass

#### Scenario: A release empties a test that no stand-in sees
- **WHEN** a release keeps the case in which omniGate must refuse to start for real work, but changes the settings so that nothing forbidden is tried
- **THEN** the digest of the settings and steps differs from the list, and the release does not pass

#### Scenario: A release calls a group not applicable
- **WHEN** a release can start as a service and leaves out a group that the list assigns to such releases
- **THEN** the release does not pass and the missing group is named

#### Scenario: The list gains a case
- **WHEN** openXfactory adds a case after a mistake was found
- **THEN** the Foundry tests its selected release against the new list, and an earlier pass no longer counts for the next selection
- **AND** if the release fails, the result is published and no parent newly selects it

#### Scenario: A shared contract changes
- **WHEN** openXfactory changes a contract that omniGate uses
- **THEN** it tests the change with the shared stand-ins before any omniGate release uses it

#### Scenario: Someone starts a broken version for real work
- **WHEN** a deliberately broken version of the service is started with settings for real work
- **THEN** it refuses to start
