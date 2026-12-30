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

**Modified over `split-factory-components`'s addition by give-openxteams-its-own-triad (2026-12-29):** — that ratified change adds this requirement, and `give-omnigate-its-own-triad` has already modified it. Neither has been archived. This block keeps all of their text and adds openXteams as a component that only xMind selects.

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
A part MAY have its own Triad when it has working code or definitions that it can test and
release apart from its parent. Each new Triad SHALL need a ratified change that names its one
parent, and the owner's separate approval to create the repositories. Until then the part
SHALL stay a package inside its parent. A Triad SHALL NOT imply that the part runs as a
separate service.

#### Scenario: A part is only a name
- **WHEN** someone proposes repositories for a part that has no code or definitions yet
- **THEN** the part stays with its parent until it has something to release

#### Scenario: A part moves out of its parent
- **WHEN** a ratified change gives a part its own Triad
- **THEN** its parent selects it at an exact tested version, and no second copy stays in the parent

### Requirement: An assembly records how its parts connect

Each assembly that selects parts SHALL keep one wiring file. For every part it SHALL name the
API versions that the part offers, the API versions that it needs from other parts, and whether
each connection is a package call or a service call. A check SHALL refuse a selection in which
a needed version is not offered. The part that offers an API SHALL define it in its own spec
leg, unless openXfactory publishes it as a shared contract. The wiring file SHALL NOT redefine
an API and SHALL NOT contain an address, key or client detail. A part SHALL keep offering an
API version until no selected caller needs it.

#### Scenario: Versions do not match
- **WHEN** an assembly selects a caller that needs version 2 of an API and a part that offers only version 1
- **THEN** the check refuses the selection and names both parts

#### Scenario: A package becomes a service
- **WHEN** an assembly changes a connection from a package call to a service call
- **THEN** the API version stays the same, and the caller needs no change to what it asks

#### Scenario: An address appears in the wiring file
- **WHEN** a change adds a real address or key to the wiring file
- **THEN** the check refuses the change

### Requirement: A part runs as a service only for a stated reason

openXteams, openXapproval, openXagent, openXmem and omniXgate SHALL each be designed to run as
a separate service. openXrecord SHALL run inside the openXapproval service. Every other part
SHALL start as a package. A package SHALL become a service only through a reviewed change that
names its reason: its own data, special permissions or the need to keep running when others
stop. Each service SHALL be the only one that reads or writes its own records, SHALL check the
identity of every caller, and SHALL report whether it is healthy. When a service cannot be
reached, its caller SHALL NOT treat that as an approval or as permission.

#### Scenario: A service is down
- **WHEN** a caller cannot reach openXapproval
- **THEN** nothing is approved, and the caller waits or reports the failure

#### Scenario: A service reads another's records
- **WHEN** one service opens another service's database
- **THEN** its check fails and no assembly selects it

#### Scenario: Someone wants a sixth service
- **WHEN** a change turns a package into a service without naming one of the three reasons
- **THEN** the change is refused

### Requirement: Only openXteams knows the engine that runs the teams

openXteams SHALL hold the only adapter for the engine that runs the management teams, which is
Hermes today. The adapter SHALL offer versioned team operations and versioned approval
operations. Every other component SHALL use those operations and SHALL NOT use the engine's
name, private interface, database or credentials to do its work. An automatic check SHALL
refuse a new direct use. Existing direct uses SHALL be on a public list that may only become
shorter. The engine's installer is outside this rule.

#### Scenario: The engine is replaced
- **WHEN** another engine takes over from Hermes and every entry has left the list
- **THEN** the change to component code is limited to openXteams, and callers keep the same operations

#### Scenario: Another component calls Hermes directly
- **WHEN** a change outside openXteams adds a call to Hermes that is not on the list
- **THEN** the check fails and names the file

#### Scenario: A released contract has Hermes in its name
- **WHEN** a component reads a released contract whose name contains Hermes
- **THEN** the check allows it, and the name stays until a major release

### Requirement: One Foreman agent leads each team

Each Domain, Tenant and Subject team SHALL have exactly one Foreman, which SHALL be an agent
with its own identity, memory and permissions. A factory SHALL have one Domain Foreman, one
Tenant Foreman for each client organization and one Subject Foreman for each customer subject.
A Foreman SHALL send each request to the agent that owns the matter, or call the council that
the team's rules name. When its agents disagree, a Foreman MAY settle the matter itself only if
the team's rules class it as low risk, the result is easy to undo and the matter does not belong
to one agent alone. It SHALL record the question, each agent's answer, its decision and its
reason before anyone acts on the decision. Any other disagreement SHALL follow the team's
escalation rule. It SHALL NOT decide a matter that belongs to one of its agents, weaken
another team's rule or approve its own work. Information SHALL NOT pass between two Tenant
teams or two Subject teams through a Foreman.

#### Scenario: Two agents disagree on a small matter
- **WHEN** two agents give different answers on a low-risk matter that is easy to undo and belongs to neither alone
- **THEN** the Foreman may settle it, and the record shows both answers and the reason

#### Scenario: Two agents disagree on a larger matter
- **WHEN** the matter is not classed as low risk, or is hard to undo
- **THEN** the Foreman follows the team's escalation rule and does not decide

#### Scenario: The decision cannot be recorded
- **WHEN** a Foreman settles a disagreement and the record cannot be saved
- **THEN** the decision does not take effect

#### Scenario: A Foreman tries to overrule security
- **WHEN** a Foreman records a decision on a matter that its security agent owns
- **THEN** the decision is refused

#### Scenario: A small team
- **WHEN** a customer subject needs no other agents
- **THEN** its Foreman works alone under the same limits

#### Scenario: Two clients share a factory
- **WHEN** one Tenant Foreman asks for information that belongs to another client
- **THEN** the request is refused

### Requirement: Approval stays apart from the teams it judges

The team operations and the approval operations SHALL be separate interfaces, with separate
permissions and tests. The approval service SHALL NOT read how a team is organized in order to
decide. A team agent SHALL NOT be able to record an approval through the team operations.

#### Scenario: A team agent records an approval
- **WHEN** a team agent uses the team operations to mark its own request as approved
- **THEN** the request is refused and nothing is approved

#### Scenario: Approval is tested alone
- **WHEN** the approval operations are tested with no team defined
- **THEN** their tests still pass

### Requirement: openXteams passes its tests without Hermes

openXteams SHALL pass its own tests with a stand-in engine, without Hermes, a production
identity, a private key from outside the test or a private repository. The Hermes adapter SHALL
pass the same shared cases as the stand-in before openXmind selects a release. Team and role
definitions SHALL NOT name an engine, a model provider or an address. Real client, patient and
project details SHALL stay out of the public repositories.

#### Scenario: A developer tests a team
- **WHEN** a developer runs the tests from a public checkout
- **THEN** a made-up request goes from a Foreman to an agent and back, and Hermes is not needed

#### Scenario: Hermes gives a different answer from the stand-in
- **WHEN** the Hermes adapter fails a shared case that the stand-in passes
- **THEN** openXmind does not select that release

#### Scenario: A role names its engine
- **WHEN** a role definition names Hermes or a model provider
- **THEN** its check fails
