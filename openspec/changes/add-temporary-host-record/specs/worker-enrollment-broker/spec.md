## MODIFIED Requirements

### Requirement: A below-floor or lease-less worker fails closed
A worker whose app version is below the floor, or whose lease has been refused, expired, or revoked, MUST stop its runner services and MUST NOT execute lane work until it is updated and holds a valid lease again. The worker SHALL report the reason in its heartbeat — `update_required` for the version floor, the refusing lease state otherwise — so the condition is legible off-machine rather than inferred from silence. The platform SHALL NOT rely on any update machinery reaching an unmanaged workstation; denial of work is the enforcement.

The only exception to needing a lease is a current temporary host record, as the
`foundry-orchestration` requirement "Temporary host record for first tests" defines. A host
that holds one MAY run the test attempts and test repository work that the record allows,
under an omniGate permit and without a lease, for the one copy of one factory worker that the
record names. The record is not a lease and does not make the host an enrolled worker. The broker
SHALL NOT accept it for enrollment, renewal, a registration token or a remove token. It
SHALL NOT permit lane work or restore a refused, expired or revoked lease.

**Modified over `add-worker-enrollment-broker`'s addition by add-temporary-host-record (2026-12-28):** — that ratified change adds this requirement and has not been archived. This block keeps all of its text and adds the temporary host record as the only exception to needing a lease.

#### Scenario: Raising the floor past a running worker stops it
- **WHEN** the floor is raised above a volunteer workstation's installed app version and its next renewal returns that floor
- **THEN** the worker's runner services stop, its heartbeat reports `update_required`, and it takes no further jobs

#### Scenario: Recovery is an update, not an override
- **WHEN** the engineer re-runs the installer at or above the floor and the worker renews
- **THEN** the lease returns to active, runner services restart, and the heartbeat clears `update_required`
- **AND** no local flag, retry, or configuration edit on the host can restore work without the version being at or above the floor

#### Scenario: An unreachable worker still loses authority
- **WHEN** a worker cannot be reached by any administrative path
- **THEN** its authority still ends at lease expiry, because authority is granted forward by renewal rather than removed after the fact

#### Scenario: A temporary host record is offered to the broker
- **WHEN** a host presents a temporary host record to enroll, renew a lease or obtain a registration or remove token
- **THEN** the broker refuses, issues nothing and records the refusal

#### Scenario: A host with a temporary record is asked to do lane work
- **WHEN** a host that holds only a temporary host record is offered work from an execution lane
- **THEN** the work does not start, because the record covers only test attempts and test repository work under an omniGate permit
