## ADDED Requirements

### Requirement: Operator consent notices have an independent hosted boundary

The closed register SHALL admit `operator-consent-notice` only through
reviewed realization. The operation SHALL default to disabled and SHALL
have no execution lane or worker. Admission SHALL require an authenticated
provider-origin checkpoint, verified routine checks and cleanup, an
unstarted attended phase, an exact workload and artifact binding, freshness,
and current independently verified workload controls.

#### Scenario: Unadmitted or out-of-scope request

- **WHEN** this operation is absent or disabled, the checkpoint is stale,
  reused, misbound, incomplete, or its controls cannot be verified
- **THEN** the clearing path refuses without selecting a runner, starting a
  browser, sending a notice, dispatching work, or changing any hold

### Requirement: Notice delivery is private and non-authorizing

An admitted and enabled operation SHALL resolve one private destination
from approved operator policy, not from the request. It SHALL atomically
reserve one notice per workload source, reset and consent class. It SHALL
use a fixed notice with safe correlation and SHALL NOT expose codes,
credentials, raw evidence, or approval links.

#### Scenario: Fresh pause with a verified recipient

- **WHEN** the verified checkpoint is fresh and a private destination and
  delivery reservation are both valid
- **THEN** the only permitted effect is one bounded private notice while work
  remains paused
- **AND** it records the disposition as notification evidence only

#### Scenario: Invalid destination or uncertain delivery

- **WHEN** a request attempts to substitute a destination, the reservation
  was previously used, or delivery status cannot be verified
- **THEN** the operation fails closed or withholds a delivery verdict,
  never broadens the destination, and never retries blindly

### Requirement: Attendance remains a separately sanctioned act

The operation SHALL NOT grant browser consent, request a device code,
resume execution, dispatch a worker, or qualify a release. A separate
attended operation SHALL verify its own approval and actual outcome.

#### Scenario: Delivery or acknowledgement is mistaken for consent

- **WHEN** a notice was delivered or acknowledged but no valid attended
  receipt exists
- **THEN** the workload remains stopped and no consent, acceptance, or
  release verdict is issued
