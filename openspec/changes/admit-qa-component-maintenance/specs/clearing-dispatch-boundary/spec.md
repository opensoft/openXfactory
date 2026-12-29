# Clearing dispatch boundary

## ADDED Requirements

### Requirement: Separate QA component maintenance

Clearing SHALL admit QA component changes only through a separately ratified maintenance operation for the approved Portfolio issuer and an explicitly enrolled QA worker. A browser job SHALL NOT execute maintenance. The release signer, human approval authority and scheduler SHALL be distinct. Independent signed approval and scheduler reservation SHALL agree on the job, target, workflow revision, release digest, action, single-use nonce and validity window of at most 15 minutes. The enrolled policy SHALL bind the expected before and after inventories and the only paths eligible to change.

#### Scenario: Confined admission
- **WHEN** the approved issuer refers to a current independently authorized release for one enrolled worker and no browser jobs are active
- **THEN** the scheduler atomically stops new admissions, drains existing readers, acquires their shared lock exclusively and rechecks that the worker is idle and the origin desktop client is closed before any mutation

#### Scenario: Concurrent admission or loss of authority
- **WHEN** a browser job races a reservation or the reservation expires or is withdrawn during maintenance
- **THEN** every browser reader holds a shared lock for its lifetime, checks durable hold and journal state under that lock, and cannot overlap the exclusive writer
- **AND** the writer stops on loss of authority and preserves the hold for independent recovery

#### Scenario: Baseline or authority drift
- **WHEN** the signers overlap, the signed fields differ, either statement exceeds 15 minutes, the origin session state is uncertain or the complete installed inventory differs from the reviewed baseline
- **THEN** the worker refuses before writing any component file

#### Scenario: Wrong operation or target
- **WHEN** a browser job requests an update, a caller requests a different machine or the release names another workflow revision
- **THEN** clearing rejects the request without changing the worker

#### Scenario: Untrusted input or replay
- **WHEN** a request supplies commands, paths, secrets, URLs, release bytes or a used reservation, or a signer or expiry check fails
- **THEN** the worker refuses mutation and returns a bounded failure

### Requirement: Independent proof and controlled release

The worker SHALL preserve an admission hold until independent measurement, worker health and both control-plane inventories agree. The worker SHALL measure all installed members and reject any write outside the reviewed paths. A separate resume decision SHALL be required. Receipt evidence SHALL exclude file contents, sign-in information and transient links.

#### Scenario: Healthy committed transition
- **WHEN** the protected observer independently verifies the complete after inventory, exact allowed changes and worker health and returns a signed response less than 30 seconds after the worker starts publishing the fresh challenge
- **THEN** the finalizer correlates the release, worker and job with the signed reservation and records the measured outcome while admission stays held pending reconciliation

#### Scenario: Failed observation
- **WHEN** the response is missing, stale, bound to another challenge, received at or beyond 30 seconds on the worker monotonic clock, or a path outside the allowed set has changed
- **THEN** the finalizer refuses success and the hold survives a restart

#### Scenario: Interrupted work
- **WHEN** the reservation lapses, an observation is ambiguous or the worker stops mid-transition
- **THEN** no success is recorded, browser jobs remain held and recovery requires a new independent authorization

#### Scenario: Recovery and reversal
- **WHEN** a new recovery grant is issued after interruption
- **THEN** the host restores only recognized transition bytes from the verified journal, refuses unexpected content and preserves the recovery barrier until a fresh independent measurement succeeds
- **AND** a committed installation requires a separately approved and signed reverse release

#### Scenario: Resume
- **WHEN** an independently authorized resume binds the held outcome, the measured component and the matching control-plane inventories
- **THEN** under exclusive access the worker rechecks the current reservation, the closed origin desktop client, the absence of pending recovery, both current control-plane inventories and a fresh challenged measurement of the full tree and worker health
- **AND** only after all checks pass may the scheduler release that hold without initiating a test or resending a document
