## Purpose

Bind a verified contributor or a managed device to exactly the logical workers that the installation owner approved.

## ADDED Requirements

### Requirement: Explicit successor negotiation
The broker SHALL accept only an explicitly negotiated successor with fresh host proof and an independently verified subject, and SHALL keep legacy enrollment unchanged.

#### Scenario: A personal contributor without a tenant
- **WHEN** a verified person with current installation consent and matching host proof uses the agreed profile
- **THEN** the broker may issue a lease without an employer, tenant or runner role

#### Scenario: Managed proof is incomplete
- **WHEN** a managed device lacks its tenant or supplies a different host
- **THEN** the broker refuses enrollment and issues no bindings

#### Scenario: A legacy client asks for ring work
- **WHEN** either existing v1 request or a mixed or unknown version is presented
- **THEN** no ring or fallback runner permission is granted

### Requirement: Single revocable installation lease
Each installation SHALL have at most one current lease and only explicitly permitted worker, ring and execution profile tuples. Operations SHALL compare generations and commit their result and receipt together.

#### Scenario: One participant serves two private rings
- **WHEN** the broker authorizes two distinct logical workers on one installation
- **THEN** both share the host lease and neither worker can use the other ring or another profile

#### Scenario: Repeated operation
- **WHEN** a still authorized caller repeats the same operation
- **THEN** the broker returns the prior receipt without advancing generation or extending the lease

#### Scenario: Expiry or revocation
- **WHEN** the parent expires or is revoked or replaced
- **THEN** all older bindings fail even if a prior receipt is available
