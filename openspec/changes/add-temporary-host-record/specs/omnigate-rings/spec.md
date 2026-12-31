## MODIFIED Requirements

### Requirement: Enforced source and data boundaries

Each job attempt SHALL identify exactly one authorized ring and its origin.
Omnigate MUST enforce the intersection of source policy, active membership,
device selection, current lease, owner limits, allowed workload, isolation and
data-release approval before dispatch and input delivery. Unknown, stale,
mismatched or missing evidence MUST deny work. Volunteer hardware MUST receive
only non-sensitive, public or expressly released inputs. Community work MUST
exclude private tenant data, patient records and customer secrets. Each attempt
MUST isolate inputs, credentials, workspace, caches and outputs across rings.
Results require current authority, matching origin and independent verification
by the responsible domain before acceptance.

The only exception to needing a current lease is a current temporary host record, as the
`foundry-orchestration` requirement "Temporary host record for first tests" defines. For
the test attempts and test repository work that the record allows, under an omniGate
permit, omniGate MAY accept it in place of the lease. The record SHALL name exactly one
ring, the private ring of the factory instance that runs the test, and one copy of one factory
worker. It SHALL satisfy the lease check, including the lease's link between a worker and the
host, for that copy and nothing else. Membership, device selection, owner limits, workload, isolation, data release
and every other check in this requirement SHALL still pass. The record SHALL NOT serve
another ring, a community ring or volunteer hardware. It SHALL NOT give ring rights to any
lease.

**Modified over `add-omnigate-rings`'s addition by add-temporary-host-record (2026-12-28):** — that ratified change adds this requirement and has not been archived. This block keeps all of its text and adds the temporary host record as the only exception to the current lease.

#### Scenario: A private job is relabeled
- **WHEN** a community request names a private clinic job, patient data, a foreign tenant or an unauthorized source
- **THEN** dispatch MUST be denied before any input or credential is released
- **AND** membership in both rings MUST NOT override that decision

#### Scenario: Work changes rings on the same computer
- **WHEN** one ring finishes and a different ring receives a slot
- **THEN** the next attempt MUST have no access to the first ring's state
- **AND** if isolation cannot be verified the affected capacity MUST remain unavailable

#### Scenario: A result arrives under a different scope
- **WHEN** an attempt result names a different source, device or ring, lacks required verification or has been revoked
- **THEN** the service MUST refuse acceptance and record a non-sensitive reason
- **AND** no retry may silently redirect that job to another ring

#### Scenario: A first test host serves its private ring

- **WHEN** a host has no lease, holds a current temporary host record that names its factory instance's private ring, and passes every other check for work that the record allows
- **THEN** omniGate may place that job there and the attempt names that ring

#### Scenario: Another check fails

- **WHEN** the host holds a current temporary host record but its owner's membership, device selection, limits or consent is missing or out of date
- **THEN** the work is denied before any input or credential is released

#### Scenario: A record is offered for another ring

- **WHEN** a temporary host record is presented for a community ring, or for any ring or worker that it does not name
- **THEN** the work is denied and the refusal is recorded

#### Scenario: The record ends

- **WHEN** the record has expired or been withdrawn and the host holds no lease, or only a lease without rights to that ring
- **THEN** no ring work starts there until the host has a lease that covers the ring or the Foundry owner approves a new record
