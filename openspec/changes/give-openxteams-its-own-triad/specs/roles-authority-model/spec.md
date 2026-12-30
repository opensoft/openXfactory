## ADDED Requirements

### Requirement: One Forman leads each team

An **xMan** SHALL be one agent on a team, and **xMen** SHALL mean two or more. A **Forman** SHALL
be the xMan who leads a team, and **Formen** SHALL mean two or more leaders. Each Domain, Tenant
and Subject team SHALL have exactly one Forman. Each installation SHALL have one Domain Forman,
one Tenant Forman and one Subject Forman for each active subject.

Forman SHALL be a title that one role on the team holds. The title SHALL NOT add a role to a
declared roster and SHALL NOT grant a permission, approval or memory. In the declared Tenant
team, the Company Policy Lead SHALL hold it. Each domain factory SHALL name the holder for its
own Domain and Subject teams.

A Forman SHALL send each request to the xMan that owns the matter, or call the council that the
team's rules name. It SHALL follow the request until it is closed. A request that no agent may
decide SHALL follow the escalation ladder.

#### Scenario: The Tenant team gets its Forman
- **WHEN** the Company Policy Lead takes the title of Tenant Forman
- **THEN** the team still has ten decision makers
- **AND** the role keeps the authority and escalation routes that it already had

#### Scenario: Two installations use one factory
- **WHEN** two clients each have their own installation of the same domain factory
- **THEN** each installation has its own Domain Forman, and the two share no memory

#### Scenario: A team has no Forman
- **WHEN** a team's Forman is withdrawn and no holder is named
- **THEN** requests that need a Forman wait or go to a person, and no other xMan takes the title by itself

### Requirement: A Forman settles only small disagreements

When xMen on its team disagree, a Forman MAY settle the matter itself only if the matter is on
the team's approved low-risk list and the result is easy to undo. The owner, or a role that the
owner names, SHALL approve that list. No Forman SHALL approve or change its own team's list. A
matter that is not on the list SHALL NOT count as low risk.

The Forman SHALL record the question, each answer, its decision and its reason in the approval
service's records before anyone acts on the decision. A decision that is not recorded SHALL have
no effect.

A Forman SHALL NOT settle, whatever the list says:

- a refusal, or a matter that needs two or more agents to agree
- a matter that belongs to one xMan
- an approval, a review opinion or a contested finding
- consent, privacy or security
- a rule of another team, or its own work

When no xMan owns such a matter, it SHALL go to a person or to another team that is authorized to
decide it. These limits SHALL also apply to a Forman that works alone.

#### Scenario: Two xMen disagree on a small matter
- **WHEN** two xMen disagree on a matter that is on the approved list and easy to undo
- **THEN** the Forman may settle it, and the record shows both answers and the reason

#### Scenario: Security refuses and another agent agrees
- **WHEN** a matter needs both a security verdict and an integration verdict, and security refuses
- **THEN** the Forman cannot settle it, and the refusal stands

#### Scenario: A matter is not on the list
- **WHEN** a Forman believes that an unlisted matter is low risk
- **THEN** it follows the team's escalation rule and does not decide

#### Scenario: The record cannot be saved
- **WHEN** a Forman settles a disagreement and the record cannot be saved
- **THEN** the decision has no effect

#### Scenario: A Forman works alone
- **WHEN** a Subject Forman with no other xMen meets a question of consent
- **THEN** the question goes to a person or an authorized team, and the Forman does not decide it

### Requirement: Team information stays with its team

Information SHALL cross from one team to another only under an approval that names the exact
information, the receiving team and the purpose. Each Tenant and each Subject SHALL have its own
workers with their own memory. A lesson from one client or subject SHALL NOT be merged into a
worker that serves another.

#### Scenario: Private subject information moves up
- **WHEN** a Subject Forman offers private subject information to a Tenant or Domain Forman without such an approval
- **THEN** the information is not passed on

#### Scenario: A useful lesson comes from one client
- **WHEN** a worker for one client learns something that would help another client's worker
- **THEN** it is not copied between them
