## ADDED Requirements

### Requirement: Station preflight reports bounded local evidence

The closed register SHALL admit a `station-preflight` operation only
through this reviewed change. It SHALL allow only the
`openbenches-shadow-qa` worker on lane `qa-preflight`, with an exact
reviewed group, dispatch label and enrolled identity. The worker SHALL
perform only local read-only checks of enrolled identity, controller and
station pins, platform prerequisites and the local fixture. The worker
SHALL NOT start WSL, run tests, accept arbitrary arguments, affect a
repository, check out code, hold repository credentials, read live release
state or change the host. Runner temporary plumbing is not an operational
write. The host job SHALL use no token scopes or secret references and
terminate within five minutes.

#### Scenario: Approved preflight produces separately verified evidence

- **WHEN** the hosted gate verifies the live hold, protected setting, a
  fresh single-use sanction and a matching enrolled worker
- **THEN** only the exact QA lane runs, producing a single
  `receipt.json` with internal-governance handling
- **AND** the hosted finalizer verifies run origin, station, correlation,
  source and controller pins, the independently enrolled station-profile
  digest, and an explicit no-WSL/no-change result
- **AND** the result is not test, release or runner-group attestation
  evidence

#### Scenario: A purported admission is incomplete or out of scope

- **WHEN** the operation is unregistered, the sanction is absent, expired,
  already consumed or bound to another request, the host is unbound, or the
  caller requests a different lane, shell command, test or offline action
- **THEN** the gate refuses before selecting a runner and never falls back
  to development, artifact or protected release runners

#### Scenario: The result is incomplete or forged

- **WHEN** the worker times out, the receipt is missing, the origin or pins
  differ, the station-profile digest is stale, or the receipt contains a
  test or release verdict
- **THEN** preflight is not verified and no automatic retry occurs
