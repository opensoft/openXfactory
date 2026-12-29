# Omnigate Rings scenario map

Status: draft
Kind: specification traceability

[Feature 051](spec.md) is the single upstream feature for the
[ratified change](../../openspec/changes/add-omnigate-rings/review/ratification.md).
Read each row as an acceptance obligation. The evidence column describes what
a conforming implementation must produce. All inputs, accounts and jobs in
these examples are synthetic.

## Coverage by source requirement

The case IDs below identify all scenarios under the named requirement.
The accountable policy owner supplies evidence. openXfactory owns the
neutral definitions, expected decisions and conformance examples.

| Source requirement | Cases | Feature requirements | Accountable owner | Positive example | Refusal or limit | Evidence due |
| --- | --- | --- | --- | --- | --- | --- |
| Public contributor registration | P01–P03 | FR-001, FR-017 | Identity provider | Verified personal signup | Unverified or unlinked identity | Account verification and empty grants |
| Signed download and explicit installation authority | P04–P06 | FR-002, FR-003 | Installer owner | Prepare device only | Missing consent or unverifiable update | Publisher, owner, release and scope decision |
| Automatic preparation and independent qualification | P07–P08 | FR-003, FR-004 | Worker host owner | Resume once and qualify one route | Expired approval or failed profile | Stage, restart and per-profile test receipt |
| Owner control of the installation | P09 | FR-014, FR-015 | Enrollment broker | Accept remote withdrawal | Refuse late results while cleanup is pending | Revocation and separate cleanup states |
| Enrollment handoff authority | I01–I04 | FR-002, FR-003 | Intake and managed delivery owners | Authorized management or voluntary preparation | No silent fallback or packaged tenant authority | Route decision and applicable tenant verification |
| Distinct private and community rings | R01–R02 | FR-001, FR-005 | Factory owner | Distinct private rings, one public listing | Duplicate provisioning and roster disclosure prevented | Ring inventory and public directory view |
| Independent admission to multiple rings | R03–R05 | FR-006, FR-017 | Ring steward | Accept invite and open memberships | Refuse replay or pending membership | Invitation outcome, terms and membership state |
| Per-device selection and independent exit | R06–R10 | FR-007, FR-014, FR-015 | Device owner and membership service | Different subsets on two devices | No work after suspension or expanded scope | Device revisions and affected grants |
| Enforced source and data boundaries | R11–R13 | FR-008, FR-009, FR-017 | Source domain and dispatch owners | Match source and verified result | Refuse wrong origin, foreign state or late output | Release, isolation and acceptance decisions |
| Explicit device budget and per-ring shares | C01–C04 | FR-010, FR-011, FR-012 | Device owner | Show actual limits for single and split plans | Invalid or stale edit rejected in full | Before and after plan plus effective limits |
| Atomic capacity enforcement and availability | C05–C07 | FR-010, FR-012, FR-013 | Scheduler and worker host owners | One winner for last slot | Duplicate or uncertain capacity unavailable | Reservation, usage and reclamation history |
| Durable owner controls and usage | C08–C10 | FR-014, FR-015, FR-016 | Device control owner | Persist a pause and report activity | No increase from stale settings or release of job content | Control history, owner view and scoped usage |

FR-018 applies to every row. SC-001 covers P01–P03 and I03. SC-002 covers
the whole matrix. SC-003 covers C01–C07. SC-004 covers R01–R13 and P08.
SC-005 covers I01–I04, P04–P09 and C08–C10. SC-006 compares all consumer
outcomes and the additional compatibility cases below.

## Additional contract checks

| Case | Expected behavior | Reviewer and evidence |
| --- | --- | --- |
| X01 · Compatibility | An earlier fleet or volunteer lease retains its old behavior and adds zero ring rights. Refuse unsupported revisions. | Broker owner compares existing examples before and after adoption. |
| X02 · Idempotency | A repeat by the authorized caller returns one outcome. Reusing a request for a different person, device or payload is a conflict. | Service owner presents original and repeated decisions with unchanged counters. |
| X03 · Accounting | Two independent consumers agree on all limits and reasons. A fractional unit rounds down. Overhead and retained bytes remain charged until reclaimed. | Conformance owner compares expected totals and rejects disagreement. |
| X04 · Visibility | An owner sees device totals. One ring's steward sees only that ring's permitted evidence. Neither report contains job content or secrets. | Domain owner compares two scoped reports from the same synthetic run. |

## Acceptance cases

Each source link leads to the complete governing scenarios. A passing
consumer must reproduce the stated outcome and preserve unaffected scopes.

### [omnigate-participation](../../openspec/changes/add-omnigate-rings/specs/omnigate-participation/spec.md)

- P01 · Independent volunteer starts from the web
- P02 · An existing contributor follows an invitation
- P03 · Verification is incomplete
- P04 · Owner declines work
- P05 · Another person controls the computer
- P06 · A release or update cannot be verified
- P07 · A restart interrupts setup
- P08 · Only one route qualifies
- P09 · A computer goes offline before withdrawal

### [workstation-intake](../../openspec/changes/add-omnigate-rings/specs/workstation-intake/spec.md)

- I01 · Eligible unmanaged workstation is accepted
- I02 · Enrollment credential would enter the package
- I03 · A personal computer contributes without management
- I04 · A route is unavailable

### [omnigate-rings](../../openspec/changes/add-omnigate-rings/specs/omnigate-rings/spec.md)

- R01 · Two clinics buy the same factory
- R02 · A factory publishes a community
- R03 · A customer invites staff
- R04 · An invitation is misused
- R05 · A volunteer chooses multiple communities
- R06 · Clinic only means clinic only
- R07 · One contributor serves two clinics and a community
- R08 · A ring is disabled on just one device
- R09 · A person leaves one ring
- R10 · A private source changes its terms
- R11 · A private job is relabeled
- R12 · Work changes rings on the same computer
- R13 · A result arrives under a different scope

### [omnigate-compute-sharing](../../openspec/changes/add-omnigate-rings/specs/omnigate-compute-sharing/spec.md)

- C01 · A single private ring
- C02 · A contributor divides a budget four ways
- C03 · An invalid or stale edit
- C04 · A partial contribution
- C05 · Two jobs race for the last slot
- C06 · A local constraint blocks work
- C07 · A cleanup is unconfirmed
- C08 · An owner pauses one community
- C09 · An owner lowers a busy ring's share
- C10 · A web edit arrives while a PC is offline
