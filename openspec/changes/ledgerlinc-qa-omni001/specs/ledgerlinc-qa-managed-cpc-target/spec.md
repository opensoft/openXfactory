## Purpose

Bind the existing LedgerLinc QA browser operations to an enrolled managed Cloud PC and its approved test identity.

## ADDED Requirements

### Requirement: Managed LedgerLinc browser dispatch

Portfolio SHALL be the sole test dispatcher. The approved clearing entry, xFactory admission, device runtime, and hosted receipt verification SHALL bind to the same managed worker. The browser SHALL use the approved Windows and Edge identity. The initial target SHALL be the verified Omni001 Cloud PC assigned to Omni001@opensoft.one.

#### Scenario: The approved desktop is ready
- **WHEN** the Portfolio no-invoice preflight reaches the approved worker, the private QA routes are available, both apps show the approved identity and company, and the known PDF verifies
- **THEN** Portfolio SHALL record a passing readiness receipt with zero invoice fixtures issued

#### Scenario: The worker or session is unavailable
- **WHEN** the worker, installed digest, Windows or Edge identity, application session, or private QA route does not match its approval
- **THEN** the run SHALL fail before fixture issuance

### Requirement: One-invoice acceptance evidence

After a passing preflight, Portfolio SHALL admit one synthetic Client 01 invoice under a fresh single-use approval. The hosted receipt SHALL confirm the same open unposted Business Central draft, the matching linked PDF SHA-256, and zero Client 02 matches for that reference.

#### Scenario: Receipt evidence matches
- **WHEN** the worker and hosted verifier agree on the bound fixture, company, draft and PDF, and the scoped Client 02 read returns zero
- **THEN** Portfolio SHALL record a passing receipt for that exact run
