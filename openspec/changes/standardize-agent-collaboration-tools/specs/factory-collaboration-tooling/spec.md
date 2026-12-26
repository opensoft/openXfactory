## Purpose

Give every xFactory a compatible collaboration toolset while keeping domain policy, lane ownership, private connectivity and work authorization independent.

## ADDED Requirements

### Requirement: Compose three independent products

The standard xFactory development profile SHALL include version-pinned
agentTower, agentRooms and openRepoTools. openXfactory SHALL publish the
versioned API schemas, compatibility rules and executable conformance
fixtures. xFactory SHALL declare compatible product and profile revisions.
Domains SHALL supply their own policy overlays. Each product SHALL expose its
version and supported capabilities independently of a particular UI.

#### Scenario: A domain sets up a clean development environment
- **WHEN** it selects a supported composition with its own approved policy
- **THEN** it can identify the exact three product revisions and profile, negotiate capabilities and verify compatibility using an independent client
- **AND** installation alone creates no participant grants or service credentials

#### Scenario: A required capability is missing
- **WHEN** a product does not support the required privacy or delivery contract
- **THEN** the profile reports incompatibility and refuses the affected integration without silently lowering its guarantees
- **AND** existing authorized lane operations remain available

### Requirement: Use shared services for lane coordination

openRepoTools SHALL resolve participants and notifications through agentTower
and use agentRooms for discussion, requests for assistance and handoffs. It
SHALL allow multiple authorized room references per lane and multiple lanes per
room. It SHALL NOT create an independent discovery registry or message store.
The Git lane register SHALL remain authoritative and the derived SQL index
SHALL remain rebuildable and read-only for consumers.

#### Scenario: A handoff is discussed across lanes
- **WHEN** a lane participant asks for help in a room shared by two lanes and a participant with no lane responds
- **THEN** both use the same thread, only permitted clients resolve the reference and neither lane changes owner
- **AND** any subsequent transfer still requires the existing Git lane procedure

#### Scenario: The index and collaboration services are down
- **WHEN** an authorized operator works with the canonical lane register
- **THEN** the operation keeps its existing authorization and collision checks without depending on SQL, presence or messages
- **AND** the client reports communication unavailable without creating shadow records or changing queued execution

### Requirement: Preserve execution and access boundaries

A collaboration message, invitation, notification or receipt SHALL NOT supply
a credential, execution grant, approval, claim, dispatch or completion record.
Implementations SHALL reuse approved private connectivity, identity and
revocation controls. They SHALL preserve the current Hermes and CPC path for
governed work and SHALL NOT add a parallel scheduler, job queue, identity
authority or audit database.

#### Scenario: A message cites a valid job
- **WHEN** someone posts a job reference, purported approval or command
- **THEN** no command runs and no job, approval, claim or receipt is created or changed
- **AND** any later work requires independent admission through the existing governed path

#### Scenario: One path is unavailable
- **WHEN** the messaging route lacks approval or the dispatcher is unavailable
- **THEN** the client reports the affected operation unavailable without widening transport permissions or initiating a fallback job

### Requirement: Preserve the existing board during transition

Migration SHALL keep the existing board usable. An optional adapter SHALL
publish only explicitly approved durable outcomes to an authorized audience,
with stable provenance, destination-specific deduplication and loop prevention.
Routing labels SHALL NOT be treated as an access boundary.

#### Scenario: An operator retries an approved handoff
- **WHEN** the same approved outcome is sent twice to the same permitted destination
- **THEN** at most one durable board record is visible and no automatic reimport occurs
- **AND** a private transcript or unapproved change is withheld even if a matching board label exists

### Requirement: Verify adoption with independent evidence

The profile SHALL provide positive and negative fixtures, release identities,
evidence scope and rollback checks. A live automatic qualification SHALL
require each ordered pilot direction to prove an authenticated, correlated
reply from the selected agent without human intervention. Adoption SHALL be
tracked per factory against its exact pins, policy, verification and rollback
evidence. A tool installation or successful pilot SHALL NOT establish
fleet-wide adoption.

#### Scenario: One directed test is missing
- **WHEN** five of six ordered paths pass and the last has only a storage or transport receipt
- **THEN** the missing path remains unqualified and the pilot cannot pass

#### Scenario: A deployment rolls back
- **WHEN** a product reverts to a previously compatible release
- **THEN** its domain rechecks compatibility, privacy and replay against the restored pins before resuming automatic delivery
- **AND** results for the superseded combination stay historical without affecting other factories
