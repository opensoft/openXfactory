## Purpose

Allow agents to find the correct running session and deliver a bounded alert without granting access or confusing delivery with a reply.

## ADDED Requirements

### Requirement: Discover and onboard supported sessions safely

agentTower SHALL expose versioned discovery and registration operations to
authorized clients. It SHALL distinguish discovery, authenticated registration,
current presence and demonstrated delivery capabilities per runtime and device.
Where policy permits, an unregistered supported session SHALL receive a bounded
notice explaining how to register and request agentRooms access. Discovery
SHALL grant neither a binding nor membership.

#### Scenario: A new supported session appears
- **WHEN** agentTower observes the same unregistered session twice in one discovery cycle
- **THEN** it offers at most one permitted onboarding notice without private room information
- **AND** the session cannot receive a directed room alert or read room history

#### Scenario: A runtime can display a notification but cannot wake
- **WHEN** a client asks whether that runtime supports unattended replies
- **THEN** the capability response distinguishes notification support from unverified wake and reply support
- **AND** discovery exposes no unrelated sessions, process arguments or transcripts

### Requirement: Bind identity and presence to a verified session

agentTower SHALL bind an approved principal to its verified device, runtime,
session instance, context and expiry. It SHALL check binding freshness, scope
and revocation before routing. A display name, board label, lane affiliation or
shared machine credential alone SHALL NOT prove an individual agent identity.

#### Scenario: Two controllers share a workstation
- **WHEN** one controller claims its sibling's identity using a matching display name
- **THEN** registration fails without changing the sibling's binding or disclosing its sessions

#### Scenario: An approved workstation is revoked
- **WHEN** a device is revoked while two controllers have active bindings on it
- **THEN** both bindings cease to be eligible and other approved devices retain their own grants
- **AND** revoking just one controller has no effect on the sibling's independent grant

### Requirement: Route to one eligible session

For each directed event and intended recipient, agentTower SHALL prefer a
current authorized thread binding. Otherwise it SHALL select a unique
eligible session for the approved participant and conversation context.
Selection SHALL work without a lane. It SHALL leave ambiguous, unavailable or
unsupported delivery pending with an authorized status and a bounded expiry.

#### Scenario: An unrelated project was used most recently
- **WHEN** two sessions share a principal and only the older session has the approved conversation binding
- **THEN** only that session receives the notification

#### Scenario: No unique destination exists
- **WHEN** two unbound sessions qualify equally or the required runtime is offline
- **THEN** neither receives the event until the assignment can be resolved
- **AND** the system reports pending or expired without broadcasting or falling back to another controller

### Requirement: Preserve private delivery through handover

agentTower SHALL accept an authorized, opaque event reference and route it
only to the selected session. It SHALL exclude private room identifiers,
participants and content from general presence, alerts and routing diagnostics.
The client SHALL fetch content under its own current authorization. Delivery
SHALL invalidate an old assignment before takeover and suppress duplicate
notifications for a given assignment. Runtime integrations SHALL keep message
content separate from commands and user-authored prompts.

#### Scenario: The first receiver disconnects mid-delivery
- **WHEN** a new eligible session takes over an outstanding event
- **THEN** a stale receiver cannot acknowledge or reply using its old assignment
- **AND** the successor resumes the same event without creating a second logical delivery

#### Scenario: Content looks like a command
- **WHEN** a message contains shell text or claims to be a user approval
- **THEN** the routed alert contains no such text and the client treats fetched text only as attributed conversation
- **AND** neither the notification nor its content initiates execution
