## MODIFIED Requirements

### Requirement: Published operations are the factory interface

A conforming DomainXfactory SHALL map every supported client action to a versioned
machine-readable API operation or a declared compatibility adapter to that operation. The
contract MUST specify scope, input bounds, preconditions, allowed outcomes, retry semantics,
compatibility and examples. Discovery SHALL expose only authorized resources, available
actions and their observed revisions. Unknown operations, roles and incompatible revisions
MUST fail closed.

Every factory request a shipped first-party client issues MUST resolve to a mapped operation
or a declared compatibility adapter, and each such operation MUST be invocable by an
independent client holding equivalent authority. Discovery SHALL state the supported contract
versions.

The profile SHALL define neutral outcome classes. Each domain SHALL map its own error codes to
them in its published contract, and the profile SHALL NOT require a neutral error-code
vocabulary of a domain that has not adopted the API shape. A domain that has adopted it SHALL use
the base codes of `factory-api-shape` and MAY extend them with its own.

**Modified over `standardize-headless-api-first-factories`'s addition by define-headless-api-shape (2026-12-30):** — that ratified change adds this requirement and has not been archived. This block keeps its rules for domains that have not adopted the API shape and adds the base codes for those that have.

#### Scenario: A new client discovers a bounded action

- **WHEN** a client without UI assets or a Dashboard session presents a valid scoped machine identity
- **THEN** the API describes its permitted actions and target references through published reads
- **AND** an undeclared action or a request for a different scope cannot cause a provider effect

#### Scenario: A provider stops responding

- **WHEN** an authorized inventory depends on a source that is unavailable
- **THEN** the API distinguishes unavailable data from an authoritative empty result
- **AND** the affected action cannot be enabled from stale discovery alone

#### Scenario: A first-party client uses an unmapped route

- **WHEN** requests recorded from a shipped UI on isolated fixtures include a route with no mapped operation or declared adapter
- **THEN** the conformance check fails and names the route
- **AND** every mapped operation that the UI used succeeds from the conformance driver's own identity with equivalent authority

#### Scenario: Two domains use different codes for one outcome

- **WHEN** two domains that have not adopted the API shape report an idempotency conflict under different error codes
- **THEN** the conformance driver recognizes both through each domain's declared outcome mapping
- **AND** neither domain is required to rename a published code

#### Scenario: A domain has adopted the API shape

- **WHEN** a domain that adopted the shape reports an idempotency conflict
- **THEN** the reply carries the base code `idempotency_conflict`
- **AND** any code of its own appears only as a declared extension
