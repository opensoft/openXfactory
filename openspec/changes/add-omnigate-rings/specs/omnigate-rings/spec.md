## Purpose

Let contributors choose exactly which factory instances and communities can
send work to each computer, while preserving the authority of each source.

## ADDED Requirements

### Requirement: Distinct private and community rings

A ring SHALL have a stable identifier, responsible steward, type, permitted
factory and job sources, admission rules, data limits and versioned terms.
Provisioning a purchased factory instance SHALL create one private ring for
that instance by default. A factory community SHALL have a separate identity,
explicitly approved work sources and its own membership. Ring names,
organization memberships and factory brands MUST NOT determine routing.

#### Scenario: Two clinics buy the same factory
- **WHEN** two clinics provision medXfactory and one provisioning event is retried
- **THEN** each clinic has exactly one distinct private ring for its instance
- **AND** the public directory MUST NOT expose either private ring, its members or its queued work

#### Scenario: A factory publishes a community
- **WHEN** a verified contributor browses the public directory
- **THEN** the directory MUST show the community's steward, eligible work, restrictions and admission terms
- **AND** publishing the community MUST NOT enroll existing customers or publish their workloads

### Requirement: Independent admission to multiple rings

A verified person SHALL be able to join multiple private and community rings
across factory types with one account. Private membership MUST require a
current recipient-bound invitation or an authorized steward's approval and
the person's acceptance. Open communities SHALL permit self-service admission
under published terms. Moderated communities MUST display pending status
until approved. No membership SHALL confer operator or data access rights.

#### Scenario: A customer invites staff
- **WHEN** an authorized clinic steward invites a staff member who accepts under the intended identity
- **THEN** only that clinic membership becomes active and no machine is automatically enabled
- **AND** repeating acceptance for the same completed request returns the existing outcome

#### Scenario: An invitation is misused
- **WHEN** a different person presents the invitation or a new request uses an expired, consumed or revoked invitation
- **THEN** admission MUST be refused without revealing a private roster or granting a substitute membership

#### Scenario: A volunteer chooses multiple communities
- **WHEN** a contributor accepts the terms of open medXfactory and codeXfactory communities and requests a moderated adXfactory community
- **THEN** both open memberships can be active while the third remains pending
- **AND** no purchase or private ring membership is required

### Requirement: Per-device selection and independent exit

The device owner SHALL choose an explicit subset of active memberships on
each installation. Selections MUST default to empty. The product SHALL
distinguish pausing work, disabling a ring on one device, leaving a ring
across devices, and withdrawing an entire device. Removing a ring MUST NOT
increase another share, interrupt unrelated eligible rings or require a reinstall.
A steward MAY revoke membership but MUST NOT enable a device or raise its limits.

#### Scenario: Clinic only means clinic only
- **WHEN** a person belongs to a clinic and three communities but enables only the clinic on their office PC
- **THEN** that PC MUST refuse all community jobs even while the clinic queue is empty
- **AND** a personal computer may independently enable two communities and exclude the clinic

#### Scenario: One contributor serves two clinics and a community
- **WHEN** a contributor enables two separately approved private clinic rings and one community on one eligible device
- **THEN** each concurrent attempt MUST use its own source, authorization and allocation
- **AND** losing the staff affiliation required by one clinic MUST suspend that membership and invalidate its grants across devices
- **AND** the second clinic and community MUST retain their own approvals and limits

#### Scenario: A ring is disabled on just one device
- **WHEN** the owner disables an active ring on the office computer while keeping it on a second computer
- **THEN** the service MUST revoke that ring's grants on the office computer and refuse further dispatch to it
- **AND** the membership and approved selection on the second computer MUST remain intact

#### Scenario: A person leaves one ring
- **WHEN** the person leaves a ring or the steward revokes their membership
- **THEN** the service MUST invalidate that membership's work grants across all devices and deny new inputs and late results
- **AND** other memberships and budgets MUST remain unchanged
- **AND** rejoining MUST NOT restore prior device selections without renewed consent

#### Scenario: A private source changes its terms
- **WHEN** a ring adds a source, expands permitted data or changes the work classes beyond approved scope
- **THEN** affected work MUST wait for acceptance of the changed terms and renewed device consent
- **AND** stricter restrictions and revocations MUST take effect without waiting for acceptance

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
