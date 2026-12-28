## ADDED Requirements

### Requirement: Callers use shared approval operations

xMind SHALL offer versioned operations for jobs, approvals, reviews, policy, records and
service status. Every approval service SHALL offer the same operations with the same
meaning. A caller SHALL NOT need the name, database, private API or credentials of the
service behind them. The adapter SHALL NOT hold policy or approvals of its own, decide a
request or change a decision. Every failed answer SHALL say whether the request was refused,
had no effect or has an unknown effect.

#### Scenario: The service behind the operations changes

- **WHEN** a new approval service takes over
- **THEN** callers use the same operations and versions, and earlier identifiers still work

#### Scenario: The service gives an error

- **WHEN** the approval service times out or returns an answer the adapter does not recognize
- **THEN** the caller is told the effect is unknown and never receives an approval

#### Scenario: A caller asks for an unsupported version

- **WHEN** a caller needs an operation or version that the active service does not offer
- **THEN** the request is refused before anything is recorded

### Requirement: Exactly one approval service is active

Each installation SHALL record one active approval service and its term. A term SHALL be a
number that rises with every activation and is never reused. Each answer SHALL carry the
service's verified identity and term. A caller SHALL refuse an approval, claim or outcome
from a service that is not active or whose term is lower than one it has already seen. No
decision SHALL be made by combining two services. If the active service cannot be reached,
nothing SHALL be approved and no other product SHALL take over automatically.

#### Scenario: The old service is still running

- **WHEN** a replaced service sends an approval with its old term
- **THEN** callers refuse it and record the refusal

#### Scenario: An old backup is started

- **WHEN** a service is restored from a backup taken before the current term
- **THEN** it cannot approve work, hand out claims or record outcomes

#### Scenario: The active service is down

- **WHEN** the active service cannot be reached
- **THEN** new approvals wait and work that needs one does not start

### Requirement: Records can leave the service complete and unchanged

The active service SHALL be able to export every governed record as one package at any time.
The package SHALL keep each record's identifiers, times, content and digests, and SHALL
include withdrawals, the history of terms, exact policy versions and a list of its contents
with counts and digests. Every record type a service keeps SHALL have a published format. A
service SHALL NOT be replaced while any governed record lacks one. The package SHALL NOT
contain keys, passwords, tokens or other secrets. It SHALL keep the source's access limits
between tenants and subjects. A package SHALL be made and checked on a schedule, and a
failed check SHALL alert the owner.

#### Scenario: A record is missing

- **WHEN** the package's counts or digests do not match its contents or the source
- **THEN** the package is refused and cannot be used to change services

#### Scenario: The package holds a secret

- **WHEN** a check finds a credential in the package
- **THEN** the package is refused, access to it is closed and the owner is alerted

### Requirement: Moving a record does not create authority

A new service SHALL verify an imported approval's target, policy, reviewer, grant, expiry and
withdrawals before treating it as current. An approval that cannot be verified SHALL be kept
as history and SHALL NOT permit work. The new service SHALL NOT edit, re-date or decide again
an imported decision. An undecided request SHALL stay undecided. A claimed or running job
SHALL keep its claim, and an uncertain one SHALL stay held.

#### Scenario: An approval was withdrawn before the move

- **WHEN** the package contains an approval and its withdrawal
- **THEN** the new service keeps both and the approval permits nothing

#### Scenario: A job is running during the change

- **WHEN** a job was claimed before the change and may still be running
- **THEN** the claim stays with its holder and the new service does not hand the job out again

### Requirement: A service qualifies before it can be active

A candidate SHALL pass the shared tests, which SHALL include refusals for wrong targets,
expired or withdrawn authority, repeated claims, wrong reviewers and access between tenants.
It SHALL then run a trial on real requests in which its decisions are recorded and not
counted. It SHALL use the same exact policy versions as the active service. A difference that
would approve something the active service refused SHALL block the change until it is
resolved. During a trial the candidate SHALL NOT answer callers or start work.

#### Scenario: The candidate is more permissive

- **WHEN** a candidate would approve a request that the active service refused
- **THEN** the change is blocked and the difference is recorded for the owner

#### Scenario: A trial decision reaches a caller

- **WHEN** a caller receives a decision from a service that is only on trial
- **THEN** the caller refuses it because that service is not active

### Requirement: Changing services is one approved and automatic run

The owner SHALL approve each change of service once, for an exact candidate version and a
limit on how long approvals may pause. The rest of the run SHALL need no person. It SHALL
stop new requests, make a final export, import it, compare every record, stop the old
service and activate the new one with a higher term, in that order. Withdrawals SHALL be
accepted until the old service stops. Any accepted after the final export SHALL be moved and
checked before the new service starts. The old
service SHALL be proven unable to decide before the new one starts. A failed check or a
passed limit before the old service stops SHALL let it resume and alert the owner. No failure
SHALL leave two services active.

#### Scenario: The records do not match

- **WHEN** the comparison finds a missing or changed record
- **THEN** the change stops, the old service resumes and the owner is alerted

#### Scenario: An approval is withdrawn during the change

- **WHEN** someone withdraws an approval after the final export and before the old service stops
- **THEN** the withdrawal is moved before the new service starts, and the new service honors it

#### Scenario: The new service does not start

- **WHEN** the old service has stopped and the new one cannot be activated
- **THEN** nothing is approved until one service is activated with a new, higher term

### Requirement: Going back keeps newer records

Before the new service records anything, the old one MAY resume with a new, higher term. After
that, going back SHALL be a new change of service that also moves the newer records. A stopped
service's old copy SHALL NOT be made active again without them.

#### Scenario: A problem appears a week later

- **WHEN** the owner decides to return to the old service after new decisions were recorded
- **THEN** those decisions and withdrawals are moved first and the old service gets a new term
