## Purpose

Permit independent deployment and reversal of clients, APIs and workers without disrupting
work or abandoning unconfirmed consumers.

## ADDED Requirements

### Requirement: Isolated clients and trusted entry points

Each UI SHALL ship independently with only its presentation assets and approved client
bindings. It MUST access factory operations only through published APIs. Database access,
provider execution, broker credentials and worker ownership MUST remain outside the UI. A
trusted ingress or session adapter SHALL preserve identity-specific callbacks, browser
safeguards and existing authorized links. Private routes MUST precede web fallback.

#### Scenario: A UI attempts to invoke a provider

- **WHEN** a client includes a backend dependency or sends a direct factory effect to a provider
- **THEN** the conformance check fails and the client cannot be promoted

#### Scenario: A private callback reaches an unavailable client

- **WHEN** a private callback, delegated return or API request reaches the ingress with the UI absent
- **THEN** its own trusted handler enforces the declared scope or fails closed
- **AND** no static fallback labels the request successful

### Requirement: Test every supported combination in both directions

Each domain SHALL list supported versions and immutable identities for the client, API,
worker, ingress or identity adapter, queue format and store format. From the second release of
each independently releasable component, the compatibility record MUST include the immediately
preceding release as an immutable artifact, never a rebuild. The installer MUST verify
withdrawal status separately. A withdrawn predecessor may appear only in historical records.
It MUST NOT be installed, executed or offered as a rollback choice. The release owner MUST
supply a compatible, verified, non-withdrawn alternative and test both directions or block the
upgrade.

For a first release only, the release owner MUST demonstrate from release history that no
predecessor exists and rehearse returning to the existing deployment or safe withdrawal with
pending work preserved. Cross-version compatibility SHALL remain unverified until a real
predecessor exists. Missing evidence of a predecessor on upgrade MUST NOT qualify as a first
release. The release owner MUST verify both forward and rollback combinations against
independent release records before switching. A client-only release MUST leave backend
identities, restarts, ownership, queues and stored data unchanged.

Work admitted by the newer version MUST remain processable after reversal.

On a registered managed subject, a switch or reversal SHALL cross as the governed handoff of
`deployment-handoff-boundary`. The domain’s authority SHALL end at the artifacts, their
digests and the compatibility evidence.

#### Scenario: Replace and restore a UI during an active operation

- **WHEN** an operator removes the UI, installs a compatible candidate and restores its previous artifact
- **THEN** the API and worker continue with the same identities and original operation
- **AND** a fresh authorized client can reopen the saved link and retrieve the same verified outcome

#### Scenario: Upgrade a backend with the client held fixed

- **WHEN** the API and worker are each advanced and reversed independently for every supported combination
- **THEN** authorized reads, refusal semantics, pending payloads, original identifiers and evidence survive each step
- **AND** an unknown digest or unreadable queue or storage format blocks the switch

#### Scenario: A domain declares a single combination

- **WHEN** an upgrade omits the immediately preceding release from the compatibility record or supplies it as a rebuild
- **THEN** the conformance check fails and names the component

#### Scenario: Work admitted by a newer worker survives reversal

- **WHEN** an operation is admitted under the candidate worker and the worker is then reversed to the preceding release
- **THEN** the preceding worker completes or safely reconciles the operation under its original identity
- **AND** a format the preceding release cannot read blocks the upgrade before any traffic moves

#### Scenario: A reversal targets a managed surface

- **WHEN** a client, API or worker reversal targets a registered managed subject
- **THEN** the domain supplies the prior artifact digest and compatibility evidence, and the managing factory executes the change under an accepted request
- **AND** an emergency reversal outside that path is followed by a retroactive request within the policy window

#### Scenario: A component is released independently for the first time

- **WHEN** a split component has a verified empty release history
- **THEN** the gate requires a demonstrated return to the existing deployment or safe withdrawal and records cross-version proof as pending
- **AND** a second release cannot claim this exception

#### Scenario: The predecessor has been withdrawn

- **WHEN** release N follows withdrawn N−1
- **THEN** the gate excludes N−1 from deployment and rollback and requires a verified reversible pairing with an eligible release such as N−2
- **AND** without such a pairing the upgrade is blocked

### Requirement: Evidence before compatibility retirement

The owner SHALL retain each legacy adapter and alias until an inventory covers all clients,
owners and cadences. Retirement requires dated migration proof, owner confirmation,
demonstrated replacement parity, complete redacted usage observations, measured at the ingress
for every caller including unidentified ones, with zero remaining calls over an agreed window
covering the longest cadence, a compatible prior artifact and a successful restoration
rehearsal. Missing evidence MUST block retirement.

A gap in observation SHALL restart the window.

#### Scenario: A periodic client has been quiet

- **WHEN** a caller has no recent requests but its cadence, observation coverage or confirmation is incomplete
- **THEN** the adapter stays supported and the report identifies the missing evidence

#### Scenario: Restore a disabled fixture adapter

- **WHEN** a fully eligible synthetic adapter is disabled and then restored
- **THEN** the prior address and response semantics work against the original journal
- **AND** an authorized replay returns the original outcome without another writer or effect

#### Scenario: Usage observation has a gap

- **WHEN** observation at the ingress was unavailable for part of the agreed window
- **THEN** the window restarts from the end of the gap and the adapter stays supported
