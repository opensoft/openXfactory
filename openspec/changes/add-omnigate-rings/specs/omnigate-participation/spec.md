## Purpose

Let anyone sign up and let a verified owner turn a suitable computer into a
bounded, independently revocable Omnigate contributor through a signed app.

## ADDED Requirements

### Requirement: Public contributor registration

Omnigate SHALL provide public signup and sign-in through a browser from the
website and the downloaded app. A person MUST be able to create and verify
an account without employment, an organization account, a purchase, a ring
invitation, Intune or a developer account. Registration alone MUST grant no
membership, software installation or permission to execute work.

#### Scenario: Independent volunteer starts from the web
- **WHEN** a person with a personal email and no organization verifies their account
- **THEN** they can browse listed community rings, see their terms and download the signed app
- **AND** no device is registered and no ring is selected by default

#### Scenario: An existing contributor follows an invitation
- **WHEN** the contributor opens an invitation in the app and authenticates with a linked identity
- **THEN** they can use their existing account and review the invitation separately
- **AND** a matching email alone MUST NOT link accounts or grant an invitation

#### Scenario: Verification is incomplete
- **WHEN** an unverified principal requests admission or attempts to bind a device
- **THEN** the service MUST offer verification and deny the requested operation

### Requirement: Signed download and explicit installation authority

The product SHALL offer a versioned, publisher-signed Windows installer and
verified updates. A release MUST be reusable across eligible customers and
individuals without embedding account credentials, per-device approvals or
runner tokens. The app SHALL show the verified device, route, requested
components, sources of work, total and per-ring limits, schedules, health
reporting, restart behavior and withdrawal controls before requesting consent.
It MUST distinguish permission to install from permission to run selected work.
An invitation or local elevation alone MUST NOT confer either permission.

#### Scenario: Owner declines work
- **WHEN** the owner allows installation but approves no work
- **THEN** the app may prepare the approved components but MUST keep dispatch off
- **AND** a later ring selection requires an affirmative decision for this device

#### Scenario: Another person controls the computer
- **WHEN** the signed-in person lacks authority over the installation
- **THEN** setup MUST show pending owner or administrator approval and perform no privileged changes
- **AND** expired, withdrawn or wrong-device approval MUST be rejected

#### Scenario: A release or update cannot be verified
- **WHEN** the publisher, release integrity or compatibility cannot be verified
- **THEN** setup MUST refuse the package and report how to obtain a supported release
- **AND** an update MUST NOT expand existing consent

### Requirement: Automatic preparation and independent qualification

The app SHALL check eligibility, available capacity, prerequisites and the
ability to enforce the approved limits. It SHALL automate approved setup,
including WSL 2 and a dedicated Ubuntu environment when required by a selected
profile, configure isolated workers and resume safely after an owner-scheduled
restart. It MUST preserve personal distributions and existing unrelated workers.
For each device and ring it SHALL report the current stage and a recovery
action. Ordinary work MUST wait for current approval and a successful, harmless
qualification job for that ring and execution profile.

#### Scenario: A restart interrupts setup
- **WHEN** a prerequisite requires a restart
- **THEN** the owner can defer it and the affected route remains pending
- **AND** after restart setup MUST recheck authority, reuse completed steps and avoid duplicate registrations
- **AND** withdrawn or expired consent MUST stop setup before further changes or dispatch

#### Scenario: Only one route qualifies
- **WHEN** the shared installation is healthy and the approved test succeeds for one ring but fails for a second
- **THEN** the first can show Ready and the second MUST remain unavailable with a reason and retry action
- **AND** the app MUST NOT require the owner to configure Linux, run commands or handle a runner token

### Requirement: Owner control of the installation

The owner SHALL be able to pause or withdraw the entire installation locally
and revoke it through an authenticated web session if the device is lost.
Withdrawal SHALL stop new grants, invalidate outstanding authority, retire
registrations and offer separate cleanup of managed files. Unrelated files,
accounts, distributions and devices MUST remain intact.

#### Scenario: A computer goes offline before withdrawal
- **WHEN** the owner withdraws it on the web
- **THEN** the service MUST deny renewal, new work and late results immediately
- **AND** the app MUST distinguish revoked authority from unconfirmed local cleanup
- **AND** reconnection MUST reconcile the withdrawal before the device can receive anything else
