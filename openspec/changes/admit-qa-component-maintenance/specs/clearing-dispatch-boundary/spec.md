# Clearing dispatch boundary

## ADDED Requirements

### Requirement: Separate QA component maintenance

Clearing SHALL admit QA component changes only through a separately ratified maintenance operation for the approved Portfolio issuer and an explicitly enrolled QA worker. A browser job SHALL NOT execute maintenance. The release, independent approval and exclusive scheduler reservation SHALL be bound to the same reviewed operation and target.

#### Scenario: Confined admission
- **WHEN** the approved issuer refers to a current independently authorized release for one enrolled worker and no browser jobs are active
- **THEN** the scheduler can reserve that worker exclusively for the approved fixed transition with a fresh nonce

#### Scenario: Wrong operation or target
- **WHEN** a browser job requests an update, a caller requests a different machine or the release names another workflow revision
- **THEN** clearing rejects the request without changing the worker

#### Scenario: Untrusted input or replay
- **WHEN** a request supplies commands, paths, secrets, URLs, release bytes or a used reservation, or a signer or expiry check fails
- **THEN** the worker refuses mutation and returns a bounded failure

### Requirement: Independent proof and controlled release

The worker SHALL preserve an admission hold until independent measurement, worker health and both control-plane inventories agree. A separate resume decision SHALL be required. Receipt evidence SHALL exclude file contents, sign-in information and transient links.

#### Scenario: Healthy committed transition
- **WHEN** the protected observer proves the reviewed installed digest and worker health against a fresh challenge
- **THEN** the finalizer correlates the release, worker and job with the signed reservation and records the measured outcome while admission stays held pending reconciliation

#### Scenario: Interrupted work
- **WHEN** the reservation lapses, an observation is ambiguous or the worker stops mid-transition
- **THEN** no success is recorded, browser jobs remain held and recovery requires a new independent authorization

#### Scenario: Resume
- **WHEN** an independently authorized resume binds the held outcome, the measured component and the matching control-plane inventories
- **THEN** the scheduler may admit browser jobs for that worker again without initiating a test or resending a document
