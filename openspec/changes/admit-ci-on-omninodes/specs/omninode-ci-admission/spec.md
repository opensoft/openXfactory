## Purpose

Let a factory run ordinary continuous integration (CI) on machines that omniGate manages. No such
machine is registered with the code host as a standing runner, and the clearing boundary stays as
it is for the machines it governs.

These names are used throughout:

- A **CI job** is started by a code host, such as GitHub, from a workflow file in a repository.
- An **omniNode** is a machine on which omniManager starts only the factory work that omniGate has
  placed. It is **dedicated** when it does nothing else, and **shared** when a person or other work
  uses it too.
- The **Foundry owner** is the person accountable for the Foundry and its rules.
- A **pool service** is the part of a factory that receives waiting CI jobs from the code host.
- A **standing approval** admits the CI jobs of one workflow in one repository until it ends.

## ADDED Requirements

### Requirement: An omniNode is not a governed execution host

A machine SHALL become an omniNode only through a recorded conversion that the Foundry owner
approves. The record SHALL name the machine, its owner, whether it is dedicated or shared, and the
kinds of work it may run. When someone else owns the machine, it SHALL also hold that owner's
consent. A machine with no recorded mode SHALL be treated as shared.

A machine SHALL NOT be an omniNode and a governed execution host at the same time. Before omniGate
places any work on it, every governed runner group SHALL have lost that machine's runners, and no
clearing operation, lane or label SHALL still select it.

The clearing boundary SHALL continue to apply unchanged to every governed execution host. Its
rules do not apply to an omniNode, and this capability's rules apply instead. A machine that stops
being an omniNode SHALL take no factory work until a new recorded decision admits it.

#### Scenario: The machine still serves a governed runner group

- **WHEN** a machine is recorded as an omniNode while a governed runner group still holds one of its runners
- **THEN** omniGate places no work on it until that runner is gone

#### Scenario: CI is sent to a governed host

- **WHEN** an approved CI job would be placed on a governed execution host
- **THEN** omniGate refuses it, and the clearing workflow remains the only way to that host

### Requirement: A standing approval admits CI

omniGate SHALL place a CI job on an omniNode only while a standing approval covers it. Only the
Foundry owner SHALL create, widen or extend one. An agent, the pool service, a node or the person
who asks for the job SHALL NOT.

Each standing approval SHALL name:

1. one repository and one workflow file
2. the pool, and the events that may start the job
3. who may start it
4. what the job's own token may do
5. whether it uses stored secrets
6. its limits on processors, memory, time and jobs at once
7. who approved it and the date it ends

When an event runs the workflow file that the request itself carries, as a pull request does, the
approval SHALL name the people who may start it. It SHALL NOT say "anyone", because the author can
change what that job does.

A standing approval SHALL cover CI only. Agent work, and anything a person has to approve, SHALL
keep its existing approval route.

#### Scenario: A job has no approval

- **WHEN** a waiting job's repository, workflow, event or starter is not covered by a current standing approval
- **THEN** the pool service does not accept the job, no node is chosen, and the commit shows why

#### Scenario: The approval ends while a job waits

- **WHEN** a standing approval ends or is withdrawn after a job was accepted and before its first step
- **THEN** the job runs none of its steps

#### Scenario: Agent work asks for the CI route

- **WHEN** a request to run an agent names a standing CI approval as its authority
- **THEN** omniGate refuses it and points to the approval route for agent work

### Requirement: Each CI job is checked twice and starts once

omniGate SHALL check a CI job against the standing approval and free capacity before the pool
service accepts it. It SHALL check the actual job again before its first step, because the code
host, and not omniGate, chooses which waiting job a new runner receives. When no answer arrives
within 30 seconds, the job SHALL stop without running a step.

A node SHALL need an expiring, single-use permit for each start and a current lease. Only a
stand-in that the `worker-enrollment-broker` capability itself accepts SHALL replace the lease. The
permit SHALL bind one job, one attempt and one node. A job SHALL NOT be retried automatically. Running it
again SHALL be a new attempt with a new permit.

#### Scenario: The runner receives a different job

- **WHEN** the code host gives the runner a job that omniGate did not accept, or one that has already started
- **THEN** the second check refuses it before the first step

#### Scenario: A permit is used twice

- **WHEN** a permit is redeemed again, or by another node
- **THEN** omniGate refuses it and records the attempt

#### Scenario: The lease is revoked

- **WHEN** a node's lease is revoked, refused or expired
- **THEN** no new CI job starts there

### Requirement: Credentials end with the job

For a CI job, an omniNode SHALL receive only a registration that works for that one job, the token
that the code host issues to that job and any stored secret its approval allows. All of them SHALL
be gone from the node when the job ends, along with the job's files, processes and containers,
before another job starts in that slot.

An omniNode SHALL NOT hold a standing runner registration, a key or token that can create
registrations, or any repository credential between jobs.

A job that uses stored secrets SHALL run only on a dedicated omniNode, under a standing approval
that says so. Its workflow file SHALL come from a protected branch, and its pool SHALL admit only
that workflow. The Linux or Windows environment that ran it SHALL be replaced before other work.
A shared omniNode SHALL NOT run one.

#### Scenario: The node is searched between jobs

- **WHEN** an idle omniNode is searched after a CI job
- **THEN** no registration, job token, stored secret, file, process or container from that job is found

#### Scenario: A slot cannot be cleaned

- **WHEN** omniManager cannot show that a slot is clean after a job
- **THEN** no other job starts in that slot until it is

#### Scenario: A job with secrets is sent to a shared omniNode

- **WHEN** a job that uses a stored secret would be placed on a shared omniNode
- **THEN** omniGate refuses it, whatever its approval says

### Requirement: omniGate keeps the record of CI on omniNodes

omniGate SHALL record every CI job it accepts, refuses or stops, with the repository, workflow,
commit, starter, standing approval, node, permit, times, outcome and cleanup result. No record
SHALL contain a token, a registration or a secret.

A CI job MAY report its result to the code host itself, using its own token. omniGate SHALL NOT
present that result as one that clearing has checked.

#### Scenario: A refused job is looked up

- **WHEN** a person asks why a CI job did not run
- **THEN** the record names the check that refused it and the approval it was compared with

#### Scenario: A CI result is offered as clearing evidence

- **WHEN** a result from an omniNode is presented where a rule requires clearing's hosted check
- **THEN** it does not satisfy that rule
