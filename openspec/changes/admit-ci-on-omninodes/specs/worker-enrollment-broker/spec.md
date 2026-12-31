## MODIFIED Requirements

### Requirement: Token-minting authority is held only by the broker
The administration-tier GitHub App key that mints runner registration and runner REMOVE tokens SHALL be held only by the broker, under the canonical `credential-contracts` custody shapes (vaulted key custody binding, short-lived workflow-scoped runtime grants, human and domain approval before grant issuance, an audit record per action). No worker host, installer package, host manifest, escrow, or scheduled task MUST hold or be able to derive that authority, and remove-token brokering for drift repair SHALL ride the same authority and the same audit path as registration.

**One-job registrations are the only exception.** A factory's pool service, as the
`omninode-ci-admission` capability describes it, MAY create a runner registration that the
provider limits to one job. It MAY delete its own registration that no job used. It SHALL do both only:

- for its own pool in one organization
- after a node that holds a current lease, or a stand-in for one that this capability accepts, has
  redeemed omniGate's permit for that job
- with a GitHub App of its own, installed in that organization only, that can manage runners and
  read workflow runs and cannot read code or change repository settings
- with that App's key held by the pool service alone, under the same custody shapes, and an audit
  record for each registration created or deleted

It MAY also create and keep its pool's own entry at the provider, which lists waiting jobs and is not
a runner.

The pool service SHALL NOT create a standing registration, a registration token or a remove token.
It SHALL NOT change a runner group, remove another component's runner, or create a registration for
a governed execution host or a volunteer workstation. The broker alone SHALL decide which machines
may work. The pool service SHALL NOT issue, renew or change a lease.

The provider MAY offer no permission narrower than managing every runner in the organization. The
limits above SHALL then be described as the pool service's own, and never as enforced by the
provider. At least once a day, a component that cannot use the App's key SHALL compare the
organization's runners and runner groups with the records of the pool service and the broker. A
difference that no record explains SHALL stop the pool service from creating registrations until a
person has reviewed it.

**Modified over `add-worker-enrollment-broker`'s addition by admit-ci-on-omninodes (2026-12-29):** — that ratified change adds this requirement and has not been archived. This block keeps all of its text and adds one-job registrations as the only exception to it. One ratified scenario, "A host attempting to mint directly is refused", now names that exception.

#### Scenario: Hosts hold no minting credential
- **WHEN** a fully enrolled worker host is inspected — files, manifests, escrows, task definitions, environment
- **THEN** no administration-tier App key or derived credential is present anywhere on it

#### Scenario: Drift repair brokers a remove token
- **WHEN** a host must deregister a stale or orphaned runner registration
- **THEN** it requests a remove token from the broker against its lease, receives a short-lived single-use token, and the request and its outcome are audited like an enrollment
- **AND** the issuance is expressed as a `worker_removal_grant` from the contract bundle, never as a shape the broker and the host app agree on in code

#### Scenario: A host attempting to mint directly is refused
- **WHEN** any component other than the broker, or a pool service within the exception above, attempts to call the token-minting API path with an identity it holds locally
- **THEN** it has no credential capable of the call, and the attempt is visible as a failed call rather than a silent success

#### Scenario: A pool service creates a one-job registration
- **WHEN** a leased node redeems omniGate's permit for an accepted CI job
- **THEN** the pool service creates one registration limited to that job, hands it over for that node and records it
- **AND** when no job uses it, the pool service deletes it and records that too

#### Scenario: A pool service is asked for more than one job
- **WHEN** anything asks the pool service for a standing registration, a registration token, a remove token or a runner group change
- **THEN** it refuses and records the request

#### Scenario: A runner appears that no record explains
- **WHEN** the daily comparison finds a runner or a runner group change that neither the broker's nor the pool service's records explain
- **THEN** the pool service creates no more registrations until a person has reviewed the difference
