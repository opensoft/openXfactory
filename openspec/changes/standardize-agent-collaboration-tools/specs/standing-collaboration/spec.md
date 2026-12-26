# Standing collaboration

## ADDED Requirements

### Requirement: Distribute a bounded project authorization

The installation profile SHALL support opt-in standing collaboration. The domain
owner SHALL select a versioned policy and a time-limited project grant outside
the messaging channel. Clients SHALL resolve these through a trusted source,
validate the current binding and restrict behavior to the intersection of the
policy, grant, participant access, local permissions and advertised capabilities.
Enrollment alone SHALL NOT constitute approval.

#### Scenario: A new node joins
- **WHEN** a client registers with no current project grant
- **THEN** ordinary authorized alerts still work and no standing action is enabled

#### Scenario: An overlay changes
- **WHEN** an owner removes a capability or an upgrade encounters an unsupported policy version
- **THEN** the client refuses the affected operation without retaining a previous allow decision

### Requirement: Act within an approved scope without another prompt

The assigned client SHALL handle an eligible request without asking the owner
again solely because the request came from another agent. It SHALL distinguish
conversation, fixed read-only evidence and governed work. It SHALL check the
authenticated peer, recipient, session assignment, project, destination,
operation, freshness and revocation before access and again before disclosure.
Neither free text nor labels SHALL grant a capability. Clients SHALL reject
execution, privilege changes, arbitrary inputs and unapproved disclosure.

#### Scenario: An approved peer requests a status
- **WHEN** a designated idle receiver has a valid grant for that project, operation and conversation
- **THEN** it can answer once with the authorized bounded result without a new operator prompt
- **AND** the result is correlated with the actual request and responding session

#### Scenario: The owner revokes access during a turn
- **WHEN** a grant expires, is removed, becomes unverifiable or the session changes after receipt
- **THEN** no result is disclosed under the previous decision and the client records a restricted outcome

#### Scenario: A request exceeds the grant
- **WHEN** a message supplies a command, claims approval or asks for work outside its authorized scope
- **THEN** the receiver grants no additional access and initiates no job or shell operation

### Requirement: Distinguish unattended completion from delivery

Clients SHALL bound retries and suppress duplicate responses, self-replies
and receipt loops. They SHALL surface uncertain writes for reconciliation.
Evidence SHALL identify the policy revision, request, disposition and actual
receipt mode without including restricted content. A queued notification,
human-assisted answer or fixture SHALL NOT qualify as unattended completion.

#### Scenario: A recipient waits for its operator
- **WHEN** the board wakes a session and an operator approves the requested check during that turn
- **THEN** the wake passes separately and the answer is classified as human-assisted

#### Scenario: A response times out
- **WHEN** delivery cannot be reconciled after an attempted response
- **THEN** automatic replay is suppressed and the uncertain state remains visible
