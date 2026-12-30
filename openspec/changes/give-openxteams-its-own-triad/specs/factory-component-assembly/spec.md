## MODIFIED Requirements

### Requirement: Component roots form a directed dependency tree

The reference stack SHALL consume xMind, xMesh and xMuscle through their
public assembly roots. xMuscle SHALL consume the Foundry through its public
assembly root as a neutral product dependency. The Foundry SHALL consume omniGate
through its public assembly root as a product dependency. xMind SHALL consume openXteams
through its public assembly root. Each root SHALL declare exactly
one assembly, one spec leg and one code leg. Validation SHALL reject missing
required edges for the declared stage, duplicate ownership of an edge,
cross-links between siblings, direct consumption of a foreign leg, and cycles.

**Modified over `split-factory-components`'s addition by give-openxteams-its-own-triad (2026-12-29):** — that ratified change adds this requirement, and `give-omnigate-its-own-triad` has already modified it. Neither has been archived. This block starts from the omniGate change's text, keeps all of it and adds openXteams as a component that only xMind selects.

#### Scenario: A developer checks out the complete factory
- **WHEN** the developer checks out the completed stack recursively at a recorded revision
- **THEN** each component resolves to the selected assembly and its two pinned legs
- **AND** the only route to the Foundry in this graph passes through xMuscle
- **AND** the only route to omniGate passes through the Foundry
- **AND** the only route to openXteams passes through xMind

#### Scenario: A second Foundry selection appears
- **WHEN** a change adds a direct Foundry pin to the reference stack or makes the Foundry depend on its parent assembly
- **THEN** validation refuses the topology and identifies the offending edge

#### Scenario: A second omniGate selection appears
- **WHEN** a change makes anything other than the Foundry mount omniGate as a component, including a domain factory, or makes omniGate depend on the Foundry
- **THEN** validation refuses the topology and identifies the offending edge

#### Scenario: A second openXteams selection appears
- **WHEN** a change makes anything other than xMind mount openXteams as a component, or makes openXteams depend on xMind
- **THEN** validation refuses the topology and identifies the offending edge

#### Scenario: A parent has not been updated yet
- **WHEN** a parent selects a Foundry revision that contains omniGate, or an xMind revision that contains openXteams, before the parent's own check accepts it
- **THEN** the parent refuses the new selection and keeps its last accepted one

## ADDED Requirements

### Requirement: A part gets its own Triad when it has something to release

xMind, xMesh and xMuscle SHALL each act as the assembly that selects the parts of its layer.
A part MAY have its own Triad when it holds working code or definitions of its own that it can
test and release apart from its parent. Files that another repository holds SHALL NOT count. Each
new Triad SHALL need a ratified change that names its one parent, and the owner's separate
approval to create the repositories. Until then the part SHALL stay a package inside its parent.
A Triad SHALL NOT imply that the part runs as a separate service.

#### Scenario: A part is only a name
- **WHEN** someone proposes repositories for a part that has no code or definitions yet
- **THEN** the part stays with its parent until it has something to release

#### Scenario: A part moves out of its parent
- **WHEN** a ratified change gives a part its own Triad
- **THEN** its parent selects it at an exact tested version, and no second copy stays in the parent

### Requirement: An X name is the same product with our settings

Where a neutral product has an X name in this stack, the X name SHALL mean that product's
released code with this stack's settings and connections. It SHALL NOT mean a changed copy, a
second service or a second set of records. This covers omniXgate for omniGate, omniXmanager for
omniManager, omniXworker for omniWorker and openXagent for openAgent. A rule about the neutral
product SHALL also hold under its X name.

#### Scenario: A builder creates a second gate
- **WHEN** a change adds a separate omniXgate service beside omniGate, or a changed copy of its code
- **THEN** the change is refused

#### Scenario: The Foundry selects the gate
- **WHEN** the Foundry selects omniGate for this stack
- **THEN** omniXgate names that same selection with this stack's settings

### Requirement: An assembly records how its parts connect

Each assembly that selects parts SHALL keep one wiring file. For every part it SHALL name the
exact API versions that the part offers and needs, and whether each connection is a package call
or a service call. The assembly SHALL check the connections between its own parts. It SHALL list
every need that its own parts do not meet, and every API that it offers to others. The next
parent SHALL check what it can and pass on the rest. openXfactory SHALL check the connections
between xMind, xMesh and xMuscle, and SHALL refuse a selection that leaves a need unmet.

The part that offers an API SHALL define it in its own spec leg. An API that is used outside its
own layer SHALL be defined in or referenced from openXfactory's contracts. The wiring file SHALL
NOT redefine an API and SHALL NOT contain an address, key or client detail. Each release SHALL
list the API versions that it drops. An assembly SHALL refuse a release that drops a version
that one of its selected callers needs, and SHALL keep its last accepted selection.

#### Scenario: Versions do not match
- **WHEN** an assembly selects a caller that needs version 2 of an API and a part that offers only version 1
- **THEN** the check refuses the selection and names both parts

#### Scenario: A part needs something from another layer
- **WHEN** openXteams needs a memory API that openXmem offers in xMesh
- **THEN** openXmind lists the need and still passes its own check
- **AND** openXfactory refuses the combined selection unless xMesh offers that exact version

#### Scenario: A release drops an old version
- **WHEN** a release no longer offers an API version that a selected caller needs
- **THEN** the assembly keeps the previous release
- **AND** a factory that stays on an earlier selection is not affected

#### Scenario: A package becomes a service
- **WHEN** an assembly changes a connection from a package call to a service call
- **THEN** the API version stays the same, and the caller needs no change to what it asks

#### Scenario: An address appears in the wiring file
- **WHEN** a change adds a real address or key to the wiring file
- **THEN** the check refuses the change

### Requirement: A shared part runs as a service only for a stated reason

openXteams, openXapproval, openXagent, openXmem and omniXgate SHALL each be designed to run as
a separate service. openXrecord SHALL run inside the openXapproval service. Every other shared
part SHALL start as a package. This rule SHALL NOT cover programs that run on one machine, such
as omniXmanager and the programs that it starts. A package SHALL become a service only through a
reviewed change that names its reason: its own data, special permissions or the need to keep
running when others stop. Each service SHALL be the only one that reads or writes its own
records, SHALL check the identity of every caller, and SHALL report whether it is healthy. When a
service cannot be reached, its caller SHALL NOT treat that as an approval or as permission.

#### Scenario: A service is down
- **WHEN** a caller cannot reach openXapproval
- **THEN** nothing is approved, and the caller waits or reports the failure

#### Scenario: A service reads another's records
- **WHEN** one service opens another service's database
- **THEN** its check fails and no assembly selects it

#### Scenario: Someone wants a sixth service
- **WHEN** a change turns a package into a service without naming one of the three reasons
- **THEN** the change is refused

### Requirement: An adapter stands between our parts and Hermes

Hermes Agent, which runs agents, and the Hermes approval service SHALL each have their own
adapter. openXteams SHALL hold the adapter for Hermes Agent. openXapproval SHALL hold the adapter
for the approval service and its keys. No other component SHALL call either program's private
interface, import its code, open its database or hold its keys. openXteams and the xMen SHALL NOT
hold a key that can record an approval. A different approval service SHALL bring its own adapter
and follow the rules for changing services.

Each repository SHALL run the shared check on itself and own its list of remaining direct uses.
The list MAY only become shorter, and openXfactory SHALL publish the combined list. The check
SHALL allow the name Hermes. It SHALL NOT cover the installers, released contracts with their
validators and fixtures, or the role files that a domain factory declares.

#### Scenario: Hermes Agent is replaced
- **WHEN** another program takes over from Hermes Agent and every direct use has left the lists
- **THEN** the change to component code is limited to its adapter
- **AND** the workers keep their IDs, roles, approved memory and history

#### Scenario: A component calls Hermes directly
- **WHEN** a change outside the two adapters adds a direct call that is not on the list
- **THEN** that repository's check fails and names the file

#### Scenario: A new factory declares its Hermes files
- **WHEN** a generated domain factory adds the role files and manifests that the shared rules require
- **THEN** the check allows them

### Requirement: Every xMan is an omniXworker

Each xMan SHALL be an omniXworker, and its worker record SHALL be the master for its ID, role,
limits, approved memory and history. The adapter SHALL build what an agent program needs from
that record for each job. A Hermes profile SHALL be such a copy and SHALL NOT be the master.
Role, authority and limits SHALL be enforced outside the agent program. A new memory or skill
SHALL return only as a suggestion and SHALL NOT change the record by itself.

While Hermes Agent runs an xMan, the adapter SHALL hold its own changes to memory and skills
apart from the record, keep its scheduler off and keep its helper agents off or within the job's
limits. The worker SHALL run in the sandbox that the job requires.

Team jobs SHALL go through omniXgate under a standing policy that no team can change or approve
for itself. When the Foundry is unavailable, a new request SHALL wait or go to a person.

#### Scenario: A profile is lost
- **WHEN** the machine that holds an xMan's Hermes profile is wiped
- **THEN** the adapter builds the profile again from the worker record, with the same ID and approved memory

#### Scenario: Hermes teaches itself a skill
- **WHEN** Hermes writes a new skill during a job
- **THEN** the skill is at most a suggestion, and the next job starts without it unless it was approved

#### Scenario: A profile claims more authority
- **WHEN** text in a profile says that the xMan may approve its own work
- **THEN** the approval is still refused, because the limit is enforced outside the profile

#### Scenario: Hermes tries to schedule work
- **WHEN** an xMan tries to start a scheduled job inside Hermes
- **THEN** nothing starts, because jobs start only through omniXgate

### Requirement: openXteams passes its tests without Hermes

openXteams SHALL pass its own tests with a stand-in agent program, without Hermes, a production
identity, a private key from outside the test or a private repository. The Hermes Agent adapter
SHALL pass the same shared cases as the stand-in before openXmind selects a release. The team
operations SHALL NOT be able to record an approval. A role definition SHALL NOT name an agent
program, a model provider or an address. Real client, patient and project details SHALL stay out
of the public repositories.

#### Scenario: A developer tests a team
- **WHEN** a developer runs the tests from a public checkout
- **THEN** a made-up request goes from a Forman to an xMan and back, and Hermes is not needed

#### Scenario: Hermes gives a different answer from the stand-in
- **WHEN** the Hermes Agent adapter fails a shared case that the stand-in passes
- **THEN** openXmind does not select that release

#### Scenario: An xMan records an approval
- **WHEN** an xMan uses the team operations to mark its own request as approved
- **THEN** the request is refused and nothing is approved

#### Scenario: A role names its agent program
- **WHEN** a role definition names Hermes or a model provider
- **THEN** its check fails
