## Purpose

Give the owner an enforceable limit for the whole computer and a separate
maximum for each ring, with predictable behavior when work overlaps or stops.

## ADDED Requirements

### Requirement: Explicit device budget and per-ring shares

Before enabling work the app SHALL ask the owner for a total CPU rate in
core equivalents, memory and managed storage ceilings, maximum simultaneous
jobs, availability windows with time zone, and idle and battery preferences.
The service SHALL enforce the stricter of available safe capacity, device
policy and owner consent. The owner SHALL assign each selected ring a
percentage of the approved CPU, memory and storage ceilings, review effective
amounts in physical units, narrow its hours and limit its concurrent jobs.
Shares MUST be between 0% and 100% with at most two decimal places. Their
sum across configured rings including paused shares MUST NOT exceed 100%.
Unassigned or unused capacity MUST remain unavailable to other rings.

#### Scenario: A single private ring
- **WHEN** an owner offers two CPU cores, 4 GiB of memory and 20 GiB of managed storage to the clinic at 100%
- **THEN** the clinic can use at most those amounts, even if the computer has additional capacity
- **AND** another ring receives zero unless the owner explicitly changes the plan

#### Scenario: A contributor divides a budget four ways
- **WHEN** an owner offers 8 CPU cores, 16 GiB memory and 80 GiB storage and assigns 50%, 25%, 12.5% and 12.5%
- **THEN** the app MUST show respective CPU ceilings of 4, 2, 1 and 1 cores
- **AND** the memory ceilings MUST be 8, 4, 2 and 2 GiB and the storage ceilings 40, 20, 10 and 10 GiB
- **AND** actual concurrency MUST also remain within the device and individual job limits

#### Scenario: An invalid or stale edit
- **WHEN** an edit totals 101%, repeats a ring, uses negative or excessive precision, requests infeasible device capacity or refers to a superseded revision
- **THEN** the entire edit MUST be refused with a reason and the last approved limits retained
- **AND** the client MUST show the current plan without silently normalizing shares

#### Scenario: A partial contribution
- **WHEN** two rings receive 60% and 25% and the second has no jobs
- **THEN** the first remains capped at 60% and the unallocated 15% stays with the owner
- **AND** a zero share or an amount too small for an admissible job MUST permit no new execution for that ring

### Requirement: Atomic capacity enforcement and availability

The dispatcher and host SHALL enforce both aggregate and ring limits across
all workers and concurrent attempts. Admission MUST reserve both budgets
together, round down to enforceable units, count retained storage, honor
intersecting schedules and local availability, and reject unsupported controls.
A job MUST wait or be declined if any resource or policy fails. A retry of
the same attempt MUST NOT reserve or release the same capacity twice.

#### Scenario: Two jobs race for the last slot
- **WHEN** two individually eligible jobs compete for a single remaining device slot
- **THEN** at most one can start even if both fit their own ring limits
- **AND** a lost response followed by a retry MUST preserve a single reservation

#### Scenario: A local constraint blocks work
- **WHEN** the user returns under idle-only operation, a permitted window closes, battery policy blocks execution or a required limit cannot be enforced
- **THEN** the affected jobs MUST suspend or stop under the disclosed policy and new work MUST wait
- **AND** restarting the app MUST NOT clear the restriction

#### Scenario: A cleanup is unconfirmed
- **WHEN** a job times out with files still occupying managed storage
- **THEN** the occupied bytes MUST remain charged until confirmed reclaimed
- **AND** reusable capacity MUST exclude any execution whose termination remains uncertain

### Requirement: Durable owner controls and usage

The owner SHALL be able to inspect, edit, pause and resume each ring and
the device, including viewing current consumption and historical CPU time,
peak memory, storage use, job counts and reasons for inactivity per ring.
Controls MUST survive reboot and apply across clients. Increases, broader
hours and revised work scope MUST require explicit owner approval. A
reduction MUST stop new grants immediately and constrain running work before
reporting the lower limits effective. Removing a source MUST NOT silently
redistribute its budget. Usage reports MUST exclude job content and secrets.

#### Scenario: An owner pauses one community
- **WHEN** the owner pauses one ring during work
- **THEN** it MUST admit no new jobs and MAY finish only already approved work within its original bounds and the disclosed drain deadline
- **AND** it MUST remain paused after a restart until explicit resume and fresh eligibility checks
- **AND** the other selected rings retain their existing ceilings

#### Scenario: An owner lowers a busy ring's share
- **WHEN** the new ceiling is below actual use
- **THEN** the service MUST show the reduction as pending until the host confirms enforcement
- **AND** it MUST throttle, suspend or stop excess execution, block new grants against unreclaimed capacity and preserve unrelated data
- **AND** the owner MUST see any remaining cleanup or unreachable device

#### Scenario: A web edit arrives while a PC is offline
- **WHEN** the owner reduces a budget on the web and the PC subsequently reconnects
- **THEN** the service MUST enforce the new restriction before releasing further work and the host MUST reconcile before resuming
- **AND** stale local settings or an update MUST NOT restore the larger allocation
