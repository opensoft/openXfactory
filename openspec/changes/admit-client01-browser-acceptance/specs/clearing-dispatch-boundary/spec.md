# Clearing dispatch boundary

## ADDED Requirements

### Requirement: The clearing boundary admits a fixture-bound QA browser test

The closed register SHALL admit a separate `qa-browser-acceptance` operation.
Hosted admission SHALL verify an authenticated Portfolio issuer, a current
single-use approval, an immutable test implementation, the enrolled CPC
OmniWorker, and an exact QA company, intake destination and browser origin
binding before scheduling any work. Admission SHALL atomically and durably
reserve the approval before assigning work. Retries SHALL resolve to the same
reservation. The initial binding SHALL permit only
LedgerLinc Client 01 in Opensoft's isolated QA environment.

The approved run MAY stage exactly one synthetic invoice through the isolated
intake and accept that invoice through the LedgerLinc browser interface. The
fixture issuer SHALL bind a unique reference and its original SHA-256 to
the approved run. The issued fixture SHALL also bind the expected currency,
amount and tax independently of the browser receipt. For the Client 01
baseline these are USD, 8,327 minor units total and zero minor units tax.
The issuer SHALL reconcile a lost or ambiguous send result before taking any
further action. The worker SHALL use the operator's manually authenticated QA
browser session, verify the reference before accepting it, and open the
resulting draft and linked original in the browser. At each application
navigation and immediately before each invoice or draft action, the worker
SHALL verify the current destination against the approved origin, tenant and
company binding applicable to that view. Unexpected redirects or loss of the
approved context SHALL stop the test before further application interaction.
Each action SHALL bind to the verified page and navigation state and abort if
that state changes before execution. The operation SHALL have no posting,
resend, arbitrary command, file upload, credential handling or repository
write capability. The worker SHALL receive zero runner token scopes and hold
no repository checkout under this operation.

The hosted finalizer SHALL verify job, worker, immutable workload and fixture
correlation. A passing receipt SHALL include the reference, exact company and
draft identifiers, observed open and unposted status, expected amount and
tax, and expected and downloaded SHA-256. A pass requires exactly one draft
for the reference, equality of the two hashes and a match to the independently
bound fixture currency, amount and tax. Immediately before publishing a
passing receipt, the hosted finalizer SHALL obtain a fresh, company-scoped
read of draft uniqueness and open and unposted status for the same reference
and draft identifier. An unavailable, conflicting or stale read SHALL
withhold a pass. The receipt SHALL report the draft's state as of that read
and carry the exact draft version and read time used for the confirmation.
The receipt SHALL exclude PDF bytes, authentication data
and the transient download URL.

#### Scenario: The Portfolio submits an approved browser test

- **WHEN** the enrolled Portfolio submits a current approval for the exact browser workload and QA binding
- **THEN** clearing SHALL reserve the approval for one run on the enrolled CPC
- **AND** the approved run SHALL stage at most one synthetic fixture

#### Scenario: The browser is waiting for manual sign-in

- **WHEN** the CPC browser is awaiting authentication or is outside the exact approved company context
- **THEN** the browser test SHALL withhold invoice acceptance
- **AND** no fixture SHALL be sent until the browser and staging prerequisites pass

#### Scenario: Clearing receives an invalid or replayed request

- **WHEN** the binding or caller differs, the approval is expired or consumed, or the caller supplies arbitrary payload
- **THEN** clearing SHALL refuse the request before allocating the worker or staging an invoice

#### Scenario: A browser redirect escapes the approved context

- **WHEN** an application navigation leaves the enrolled origin, tenant or company
- **THEN** the worker SHALL stop before another application action

#### Scenario: A result passes exact draft and PDF checks

- **WHEN** the worker observes one open unposted QA draft for the approved reference and hashes the PDF downloaded from that draft's link
- **THEN** the finalizer SHALL publish a passing receipt only if the fixture, worker, draft, expected currency and totals, file hashes and fresh draft read agree

#### Scenario: The draft changes before receipt publication

- **WHEN** the fresh company-scoped read cannot confirm the same unique draft is open and unposted
- **THEN** the finalizer SHALL withhold a passing receipt

#### Scenario: Acceptance or evidence is incomplete

- **WHEN** the send or create outcome is ambiguous, the draft is missing, duplicated or posted, or the hash disagrees
- **THEN** the run SHALL record its incomplete or failed stage
- **AND** it SHALL suppress repeat send and create actions for the same approval
