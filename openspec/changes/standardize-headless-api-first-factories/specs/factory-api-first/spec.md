## Purpose

Define how every DomainXfactory exposes governed capabilities to independently authenticated
clients while preserving domain authority and data isolation.

In this capability and its three sibling capabilities, client means calling software such as a
UI, CLI, automation or tool adapter. It never names the legacy `client` layer, which the layer
vocabulary calls tenant.

## ADDED Requirements

### Requirement: Published operations are the factory interface

A conforming DomainXfactory SHALL map every supported client action to a versioned
machine-readable API operation or a declared compatibility adapter to that operation. The
contract MUST specify scope, input bounds, preconditions, allowed outcomes, retry semantics,
compatibility and examples. Discovery SHALL expose only authorized resources, available
actions and their observed revisions. Unknown operations, roles and incompatible revisions
MUST fail closed.

Every factory request a shipped first-party client issues MUST resolve to a mapped operation
or a declared compatibility adapter, and each such operation MUST be invocable by an
independent client holding equivalent authority. Discovery SHALL state the supported contract
versions.

The profile SHALL define neutral outcome classes. Each domain SHALL map its own error codes to
them in its published contract, and the profile SHALL NOT require a neutral error-code
vocabulary.

#### Scenario: A new client discovers a bounded action

- **WHEN** a client without UI assets or a Dashboard session presents a valid scoped machine identity
- **THEN** the API describes its permitted actions and target references through published reads
- **AND** an undeclared action or a request for a different scope cannot cause a provider effect

#### Scenario: A provider stops responding

- **WHEN** an authorized inventory depends on a source that is unavailable
- **THEN** the API distinguishes unavailable data from an authoritative empty result
- **AND** the affected action cannot be enabled from stale discovery alone

#### Scenario: A first-party client uses an unmapped route

- **WHEN** requests recorded from a shipped UI on isolated fixtures include a route with no mapped operation or declared adapter
- **THEN** the conformance check fails and names the route
- **AND** every mapped operation that the UI used succeeds from the conformance driver's own identity with equivalent authority

#### Scenario: Two domains use different codes for one outcome

- **WHEN** two domains report an idempotency conflict under different error codes
- **THEN** the conformance driver recognizes both through each domain's declared outcome mapping
- **AND** neither domain is required to rename a published code

### Requirement: Application services own decisions and state changes

All supported transports, scheduled work and compatibility adapters SHALL invoke the same
domain application decisions for equivalent intent. Each decision MUST apply the intersection
of the current client grant, effective actor, tenant, target, applicable subject, purpose,
revision and required approvals before acting. An unavailable authority source MUST result in
denial. Earlier discovery or admission SHALL NOT substitute for authorization at use. Each
attempted command SHALL produce a redacted, correlated decision record naming the verified
identity where available, the resource and the policy revision. Before any effect, the service MUST
durably record its decision or refuse the command. If recording fails after dispatch, it
MUST suspend affected work for reconciliation and preserve the original reference.

For each published operation, every supported transport, schedule and adapter MUST yield
identical outcomes for permission, denial, missing approval, revoked grant and stale revision.
An approval SHALL be bound to the canonical intent fingerprint and observed revision and MUST
NOT satisfy a different intent. A definitive refusal before dispatch SHALL be terminal, and a
later grant MUST NOT revive it. A worker or tool profile SHALL propose follow-up work only
through governed admission, and an advisory tool profile MUST NOT submit a command.

#### Scenario: A second transport retries a stale edit

- **WHEN** two approved clients submit the same edit against a superseded revision on equivalent isolated fixtures
- **THEN** both encounter the same revision conflict and neither changes state
- **AND** each attempt has a traceable refusal without sensitive input

#### Scenario: Authority expires while work is pending

- **WHEN** an applicable grant, consent or approval is withdrawn after admission and before the effect
- **THEN** the execution owner withholds the effect and records the denial or required reconciliation

#### Scenario: Two transports diverge on a decision

- **WHEN** the conformance driver submits each case of the decision vector for one operation through every supported transport, schedule and adapter
- **THEN** every path returns the same outcome for the same case
- **AND** any divergence fails the check and names the operation, path and case

#### Scenario: An authority source is unavailable

- **WHEN** a consent, grant or approval source cannot be reached while a decision is evaluated
- **THEN** the service denies the request and records the unavailable source
- **AND** no effect is dispatched from a cached or earlier answer

#### Scenario: A refused request meets a later grant

- **WHEN** a command is definitively refused before dispatch and the missing grant is issued afterwards
- **THEN** the refused operation stays terminal and produces no effect
- **AND** only a new authorized submission can start the work

#### Scenario: No decision sink is in effect

- **WHEN** a command is attempted while the decision record sink is absent or failing
- **THEN** the command fails without an effect
- **AND** readiness reports the affected operations as unavailable

#### Scenario: An approval is reused for a different intent

- **WHEN** a request presents an approval bound to another fingerprint or a superseded revision
- **THEN** the service refuses it and the original approval remains intact

#### Scenario: A worker originates work outside admission

- **WHEN** a worker or an advisory tool profile attempts to start a command without governed admission
- **THEN** the service refuses the attempt and records it
- **AND** a proposal submitted through admission is decided like any other request

### Requirement: Separate identities and filter before disclosure

The service SHALL distinguish browser sessions, delegated clients and machine principals. It
MUST verify the trusted binding for the operation and preserve browser request protections and
human-only decisions. Every projection, aggregate, cache, export and evidence read MUST apply
authorization before disclosure. The domain SHALL determine which information may leave its
custody.

A human-only decision SHALL be recordable through any conforming client that presents the
domain’s trusted human-bound authentication and MUST NOT depend on a specific first-party UI.
Only a separately verified, currently authorized human principal bound to the exact decision
and intent MAY decide. Machine or delegated identities MUST be refused even on a channel
labelled human-present. The transport MAY carry the human proof without becoming the deciding
principal. A parked decision SHALL follow the delivery rules of `roles-authority-model`, with
the situation, evidence, at most three options, one recommendation and the consequences of
each option and of silence. Silence MUST leave the decision blocked.

Each machine client SHALL hold its own grant in the `credential-contracts` shape, with issuer,
approver, expiry and audit reference, and MUST NOT act through a session another client
established.

#### Scenario: A machine attempts a human decision

- **WHEN** an authenticated machine submits a human-only decision or supplies a claimed actor in the request
- **THEN** the service refuses the decision without changing authority or issuing a grant

#### Scenario: One tenant has two subjects with different audiences

- **WHEN** a caller entitled to only one subject requests listings, totals, evidence or cached exports
- **THEN** the response exposes only the authorized subject and its permitted fields
- **AND** concealed records and nonexistent records have indistinguishable public lookup outcomes

#### Scenario: A human decides with every UI offline

- **WHEN** all UI assets are absent and an operation awaits a human-only decision
- **THEN** a replacement client presenting human-bound authentication records the decision and the operation proceeds
- **AND** the same request under a machine or delegated identity is refused and the operation stays parked

#### Scenario: A client reuses another client's session

- **WHEN** a machine client presents a session or token that another client established
- **THEN** the service refuses the request
- **AND** the first client's access is unaffected

#### Scenario: A trusted channel lacks a human decision

- **WHEN** a machine or delegated principal uses a channel marked human-present without a separately authenticated human decision
- **THEN** the domain refuses the decision, records the refusal and keeps the operation parked
- **AND** a later authorized human must present fresh proof for that exact pending decision
