## Purpose

Allow a factory to replace the launcher or runtime while clients keep using
omniGate. Keep enrollment, proof and execution authority distinct. The
`worker-identity-and-learning` capability holds the rules for omniWorkers.

These are the shared rules. Callers, launchers, node owners, approvers and other products
follow them or rely on them. The `foundry-operations` specification in
[openXfoundry](https://github.com/opensoft/openXfoundry-spec) says how omniGate, omniManager
and openBot carry them out.

These names are used throughout. The **Foundry owner** is the person accountable for this
Foundry and its rules. The **Foundry operator** is the person who runs it from day to day.
The Foundry owner names that person and does the work until then. A **node owner** owns a
machine and chooses the rings it serves. The **approval service** is the part of xMind that
records approvals, hands out claims and records outcomes. Hermes does this today.

An **xMan** is one agent on a team of xMind, and two or more are **xMen**. A **Forman** is the
xMan that leads a team, and two or more are **Formen**. These rules call on three of them, the
Domain, Tenant and Subject Formen.

A **worker copy** is one installed copy of an omniWorker on one node. It has the worker's ID
and its own copy number. An **executor** is the program on a node that runs the work of an
attempt. For agent work each Foundry approves which executors it allows. An **agent adapter**
is the part that connects one agent, such as Claude Code, to an executor. The action executor
is a smaller part inside the sandbox.

An **installation** is the factory installation that the job envelope names by its installation
ID. It is not a machine and not a program on one. A **job for a team** is a job whose approved
work order names a team. The **safety limits** of a job are its execution class, isolation level,
allowed actions, network addresses, spending cap and time limits, as the permit and the approved
work order set them.

Four parts are defined in `foundry-operations`. The **agent runtime** runs the agents of one
attempt. The **action gate** checks and records every action an agent asks for. The **key
broker** uses a model key for an agent without revealing it. Every executor that a Foundry
allows for agent work has a gate and a key broker. In this Foundry they belong to openBot. The
**recovery number** rises when omniGate or a host may have lost records, so that older permits
stop working.

## ADDED Requirements

### Requirement: Stable Foundry API

For an opted-in scope, omniGate SHALL expose versioned caller operations for
capability discovery, submission, status, cancellation and evidence. The caller
SHALL use the neutral job envelope and approved domain extensions. omniGate SHALL
authenticate the caller, resolve scope and enforce authorization on each
operation, including reads and repeat requests. Node, worker, launcher and
runtime names, credentials and native task identifiers SHALL NOT be required
inputs and SHALL NOT appear in caller discovery. A caller SHALL NOT choose a node, a
worker, a worker copy or an executor. Discovery MAY list the agents and
models a caller is allowed to request. A job identifier SHALL remain
usable after a launcher or runtime change. Every unsuccessful answer SHALL state
whether the request was refused, had no effect and may be retried, or has an
unknown effect.

#### Scenario: A caller follows a job across a change

- **WHEN** an authorized caller looks up an earlier job after a launcher or runtime change
- **THEN** the same job identifier returns its recorded state, attempts and evidence references through the same API version

#### Scenario: The caller loses access

- **WHEN** a former participant requests status, evidence or a replayed submission receipt
- **THEN** the API refuses without revealing whether that job exists or which workers participated

#### Scenario: Unsupported interface

- **WHEN** a client requires an unknown operation version or an unsupported mandatory capability
- **THEN** omniGate reports incompatibility before reserving capacity or releasing any input

#### Scenario: The effect of a request is unknown

- **WHEN** omniGate cannot establish whether a submitted job reached a node
- **THEN** the caller receives the unknown class with the job identifier and is directed to read status

### Requirement: Separate collaboration from job authority

The Foundry SHALL evaluate its own workflow, job and worker permissions
independently of openAgent participation in xMesh. An agentTower assignment
or presence report SHALL NOT establish worker eligibility. An agentRooms
membership, message, acknowledgement or reply SHALL NOT approve, submit,
cancel or complete a job. A client acting on a conversation SHALL use the
same authenticated omniGate operations and current authorization as any
other client. The Foundry SHALL NOT require a room or interactive session
for a job. A shared reference SHALL NOT grant access to results. It SHALL be
opaque and SHALL be resolved under the reader's own identity.

A session registered for communication SHALL NOT hold a right to submit, approve
or cancel a job. An agent or automated client SHALL NOT approve a job it
requested. When a session and a worker share a device, they SHALL use separate
operating system accounts, agent profiles and credentials.

#### Scenario: A conversation is replayed

- **WHEN** a communication-only session receives a request to rerun a test and its notification is delivered twice
- **THEN** neither delivery nor the reply creates a job, reservation, permit or worker enrollment

#### Scenario: A worker has no interactive session

- **WHEN** an authorized client submits an approved job for which a worker qualifies and openAgent is offline
- **THEN** omniGate can admit the job using the ordinary execution checks and the worker needs no session or room membership

#### Scenario: A shared machine has independent permissions

- **WHEN** a user can reach a session on a node whose worker lease is revoked and follows a job reference without evidence access
- **THEN** the worker remains ineligible and the user receives no job details, even when the session is online

#### Scenario: A session and a worker share a device

- **WHEN** one device hosts a communication session and an enrolled worker
- **THEN** they use different operating system accounts, agent profiles and credentials and neither can read the other's files

#### Scenario: An agent approves its own request

- **WHEN** an agent requests a job and then tries to approve it
- **THEN** the approval is refused and recorded and the job does not start

### Requirement: Every attempt belongs to one ring

omniGate SHALL apply the ratified Omnigate Rings rules to every node and attempt it
runs, starting with the first job. Each attempt SHALL name exactly one ring. A factory
instance that uses only its own nodes SHALL use its default private ring.

Before a node receives ordinary work from a ring, the node owner SHALL hold a current
membership in that ring, an approved device plan and separate consent to install and to
run work. The node SHALL have been set up from the publisher's signed release. It SHALL
have passed the harmless qualification job for that ring and worker profile, which runs as
a test attempt. omniGate SHALL reserve capacity against the device and ring limits together.
It SHALL refuse a job whose ring is missing, ambiguous or not selected on the node, and
SHALL NOT move a job to another ring. A lane that omniGate does not run SHALL stay
unchanged until omniGate takes it over.

#### Scenario: A factory uses only its own nodes

- **WHEN** a factory instance with one owner submits its first job
- **THEN** the attempt names the instance's default private ring and starts only on a node whose node owner has selected that ring and approved its limits

#### Scenario: A job names no usable ring

- **WHEN** a job names no ring, more than one ring or a ring that the node has not selected
- **THEN** omniGate refuses it before reserving capacity and does not place it under another ring

#### Scenario: Another owner joins later

- **WHEN** a second node owner joins and offers a node to a ring
- **THEN** earlier attempts keep their ring and the new node receives only jobs of the rings that its node owner selected

### Requirement: Test attempts produce evidence

A **test attempt** SHALL exist only to produce evidence that a later check needs. It MAY
test the skill or behavior of a configuration, a node's isolation, a node's readiness for
a ring or a changed launcher or runtime. It SHALL have its own approval, which names the
evidence it is to produce.

omniGate SHALL waive only that evidence and an approval that cannot exist before it. Every
other check, limit, permit and record SHALL apply. A test attempt SHALL use only inputs
made for the test and no protected data. Its output SHALL serve only as evidence. It SHALL
NOT count as the result of a job and SHALL NOT qualify anything by itself.

An escape test checks a node and not the skill of a worker. For that attempt only, the
Foundry owner's approval of the exact test programs SHALL take the place of the skill
qualification and the worker approval. The approval SHALL name the digest of the programs
and every opening that they make on purpose. Only those openings MAY go beyond the limits
of the level under test.

#### Scenario: A new configuration is tested

- **WHEN** an approved test attempt runs a configuration that has no behavioral evidence yet
- **THEN** omniGate waives only that evidence, the permit and spending cap still apply and the configuration stays unqualified until the evidence is accepted

#### Scenario: Real work is marked as a test

- **WHEN** a test attempt names a real repository, client data or a use for its output other than evidence
- **THEN** omniGate refuses it before reserving capacity

#### Scenario: A new node takes its first escape test

- **WHEN** a node that has passed no level runs the approved test programs as a test attempt
- **THEN** it needs no skill qualification or isolation evidence, its permit marks the skill references as not applicable, every other check applies and the node gets no ordinary job until omniGate accepts the result

#### Scenario: The test programs differ from the approval

- **WHEN** the digest of the test programs differs from the approved one, or a test needs an opening that the approval does not name
- **THEN** omniGate refuses the attempt and nothing starts

### Requirement: omniManager chooses the worker and omniGate checks the choice

omniGate SHALL choose the node for each attempt and SHALL send the job to that node only.
The omniManager of that node SHALL choose one free worker copy there and one executor. For
agent work it SHALL also choose which of the permitted agent configurations to use. The
choice SHALL stay within the permit. It SHALL NOT raise the execution class, lower the
isolation level or avoid the action gate or the key broker. omniManager SHALL apply the
job's safety limits to every executor.

omniManager SHALL NOT approve its own choice. omniGate SHALL accept a choice only when all
of these hold:

- the attempt is open and has no accepted choice yet, and no freeze of launches applies to it
- it comes from the host that the permit names, with the same proof as a redemption, before
  the permit expires
- the current binding places that worker copy on that node, and no other attempt holds it
- the worker has a profile that the permit allows, and a current approval from the factory
  for every chosen configuration or for the fixed command, each of them permitted and
  currently qualified
- the approved work order allows the executor by version and digest, and the node's isolation
  evidence covers it where the job has an isolation level
- for agent work, the Foundry still allows that executor, and its evidence covers the exact
  version of every chosen agent
- for a job for a team, the worker's record shows exactly the installation, team, role and
  subject that the approved work order names, and no subject when it names none
- the worker is the one that a clearing operation, a review decision or a crew's record has
  named, where one of these has named a worker

For a test attempt omniGate SHALL skip only the checks that "Test attempts produce evidence"
waives or replaces. It SHALL record an accepted choice before it answers, and the choice SHALL
NOT change during the attempt. omniGate SHALL then ask the factory to sign that worker copy
out. A choice that omniGate refuses SHALL release no input. omniManager MAY offer another one
until the permit expires, as often as `foundry-operations` allows. When the factory refuses the
check-out of an accepted choice, the attempt SHALL close as never started, unless its inputs
could be read before redemption.

When no worker copy on the node fits, omniManager SHALL return the permit unused, with proof
that nothing started. The job SHALL then go to another node under a new attempt, as
`foundry-operations` allows. When no other node fits, it SHALL wait, and an operator SHALL be
able to see why. omniGate SHALL refuse it only when the job itself may no longer run, such as
after its approval has ended. A worker that is only similar SHALL NOT receive it.

#### Scenario: A node has several copies of one worker

- **WHEN** a node holds three copies of a qualified worker, one of them is free and omniManager chooses that one with an allowed executor
- **THEN** omniGate accepts the choice and asks the factory to sign out that worker copy and no other

#### Scenario: A choice fails a check

- **WHEN** omniManager chooses a worker copy that is in use or bound to another node, or a worker without a current approval
- **THEN** omniGate refuses the choice, releases no input and records the refusal

#### Scenario: A choice arrives after the job was cancelled

- **WHEN** a job is cancelled while omniManager is still choosing, and its choice then arrives before the permit expires
- **THEN** omniGate refuses the choice, no worker copy is taken and the factory is not asked for a check-out

#### Scenario: A choice goes beyond the permit

- **WHEN** omniManager chooses an executor that the approved work order does not allow, or an agent configuration that the permit does not allow
- **THEN** omniGate refuses the choice and nothing starts

#### Scenario: Only another subject's worker is free

- **WHEN** the approved work order names the Forman role of subject A's team, and the node has only the Forman of subject B's team, with the same skill
- **THEN** omniGate refuses that worker, nothing of subject B's memory is opened and the job goes to another node or waits

#### Scenario: No worker on the node fits

- **WHEN** omniManager finds no fitting worker copy on its node and returns the permit unused
- **THEN** the attempt closes as never started, its reservation is released once and another node may receive the job under a new attempt, unless its inputs could be read before redemption

### Requirement: Executors for agent work pass the same checks

omniManager SHALL reach every executor through one versioned contract for start, stop, limits,
status and results. A Foundry SHALL allow an executor for agent work only after evidence shows
all of these for every agent that it may run:

- it checks and records each action before the action runs, in a way that the agent cannot skip
- it keeps model keys away from the agent
- it refuses a model call that could pass the job's spending cap
- it keeps the agent within the job's other safety limits
- it stops the work when omniManager asks

The evidence SHALL name the exact versions of the executor, the agent adapter and the agent. It
SHALL come from tests that are not jobs of the Foundry. A sandbox that comes with an agent SHALL
NOT count as this evidence by itself. The evidence SHALL NOT take the place of a node's isolation
evidence or of the qualification of a configuration.

The Foundry owner SHALL approve the list of executors that the Foundry allows for agent work,
each by version and digest. omniGate SHALL refuse any other executor for agent work, also for a
test attempt. Taking an executor off the list SHALL prevent every new start with it. When a
failed check is the reason, that SHALL also count as a withdrawn approval for running work. The
list of one Foundry SHALL NOT change what another Foundry allows.

#### Scenario: An agent can skip the action check

- **WHEN** the tests of an executor show that an agent can run an action without a recorded check
- **THEN** the Foundry does not allow that executor, and omniGate issues no permit for a work order that lists it for agent work

#### Scenario: Another Foundry allows another executor

- **WHEN** the owner of a second Foundry approves another executor with evidence for every check
- **THEN** that Foundry's jobs may use it, and the list of this Foundry does not change

#### Scenario: An executor is taken off the list

- **WHEN** the Foundry owner takes an openBot release off the list after a job was approved with it and before its permit is redeemed
- **THEN** omniGate issues no permit, accepts no choice and redeems no permit for that release, and no input is released

### Requirement: Host-redeemed start permit

omniGate SHALL issue one expiring, single-use permit per attempt, once it has chosen the
node and reserved capacity. The permit SHALL bind the recovery number, job, attempt number,
node, lease, qualified skill and profile references, permitted configurations or fixed
command, policy, input digests, runtime capability grant reference, launcher, ring, class,
isolation level, sandbox if any, remaining allowance, start deadline, run deadline and
offline limit. For a job for a team it SHALL bind the installation, team, role and subject.
It SHALL name the mode that omniGate runs in, as the `factory-component-assembly` rules
define it. It SHALL bind the digest of the approved work order. Only a key grant, a
remaining allowance, an isolation level or the fields of a team MAY be marked as not
applicable, when the job has no use for them. So MAY the qualified skill references of a test
attempt for which "Test attempts produce evidence" waives or replaces them. omniGate SHALL check
that marking against the approved work order.

The permit SHALL name no worker and SHALL say that the worker is still open. The one
exception is a worker that a clearing operation, a review decision or a crew's record has
already named. The permit SHALL then carry that name as a limit on the choice. After
omniGate has accepted a choice, it SHALL add to its record of the permit the worker and its
version, the worker copy and its binding revision, the executor, any chosen agent
configurations, the check-out, and any context packets and access decisions for this attempt.
From then on these SHALL bind the attempt as the permit's own fields do.

The **approved work order** SHALL be a separate record that the approval service signs when
the job is approved. It SHALL hold only what is known by then and SHALL NOT change
afterward. It SHALL name every allowed action and network address, and every executor that
the job may use by version and digest. For agent work it SHALL list only executors that the
Foundry allows for agent work. It SHALL identify the fixed command or the approved runtime and
agent configurations as applicable. For agent work it SHALL bind the persona and applicable
behavioral evidence references. It SHALL also bind any selected procedure releases. omniGate
SHALL issue no permit for a work order that lacks that signature or lists an executor for agent
work that the Foundry does not allow. Work whose digest differs from the permit's SHALL NOT
start.

omniManager SHALL check the local worker mapping and redeem the permit before receiving
usable inputs or starting work. It SHALL authenticate as the bound host with a short-lived
host proof, issued by the Enrollment Broker, that names the host, lease and permit. At
redemption omniGate SHALL recheck approval, any required clearing admission record, ring
membership and selection, consent, lease revision, isolation evidence, the accepted choice,
the factory's current approval of the chosen worker, check-out, context packets, capability
grant, qualifications and reservation. Only then SHALL it count the permit as redeemed and
release the input. An accepted choice alone SHALL NOT redeem a permit, and the permit of a
closed attempt SHALL NOT be redeemed. A lease renewal that changes neither the host, the
profile nor the binding of the chosen worker copy SHALL NOT invalidate a permit. A failed
check SHALL release no input.

omniManager SHALL journal its intent before redemption and the attempt number
before a start. It SHALL refuse a number equal to or lower than the highest it has
journaled for that job, except to resume its own entry that never started. A launch
request SHALL NOT carry usable inputs, credentials or instructions. The job account
SHALL NOT be able to alter or bypass the check.

On a governed host the clearing boundary delivers its sealed request before redemption.
Until its contract keeps inputs unreadable until then, work with sensitive inputs SHALL NOT
use that route. For other work on that route, an unredeemed permit SHALL NOT prove that no
input arrived. Only host evidence or a recorded decision SHALL then close the attempt, also
when the factory refuses the check-out, the job is cancelled or another check fails.

#### Scenario: Permission changes after launch

- **WHEN** the node owner withdraws consent, the approval is withdrawn or the broker revokes the lease after launch but before redemption
- **THEN** redemption fails, no input is released, nothing starts and the refusal is recorded

#### Scenario: The chosen worker is not signed out

- **WHEN** omniGate has accepted a choice and the factory refuses the check-out or does not answer
- **THEN** the permit is not redeemed, no input is released and nothing starts, and a refusal closes the attempt as never started unless its inputs could be read before redemption

#### Scenario: The worker is withdrawn after the check-out

- **WHEN** the factory has signed out a copy of Atlas and then withdraws Atlas before the permit is redeemed
- **THEN** no input is released, the attempt closes as never started unless its inputs could be read before redemption, and once it has closed the factory checks that copy in

#### Scenario: A permit is misused

- **WHEN** a permit is replayed, has expired or is presented by a different host
- **THEN** omniGate refuses it without releasing any input and records the attempt to use it

#### Scenario: The answer to a redemption is lost

- **WHEN** the bound host repeats the same redemption with the same one-time value before it reports a start and before the permit expires
- **THEN** omniGate returns the same answer and only one start is possible

#### Scenario: A work order changes after approval

- **WHEN** one allowed action or address in a work order differs from the approved digest
- **THEN** the agent's executor refuses the work order, or omniManager refuses it for a fixed command, and nothing starts

#### Scenario: A work order was not signed

- **WHEN** a work order reaches omniGate without the approval service's signature
- **THEN** omniGate issues no permit and records the refusal

#### Scenario: A work order lists an executor that is not allowed

- **WHEN** the approved work order of an agent job lists Claude Code itself, or any other program that the Foundry does not allow for agent work, as an executor
- **THEN** omniGate issues no permit, records the refusal and nothing starts

#### Scenario: A launch arrives without a valid permit

- **WHEN** a launcher contacts a node with a missing, superseded or already redeemed permit
- **THEN** omniManager starts nothing

#### Scenario: Files arrived before redemption

- **WHEN** clearing delivered a job's files to a governed host, and the permit then expires unredeemed or the factory refuses the check-out
- **THEN** the attempt stays open until host evidence or a recorded decision closes it

#### Scenario: A permit expires unredeemed

- **WHEN** a permit passes its expiry with no redemption recorded, even though the launcher is unreachable
- **THEN** omniGate closes the attempt as never started, releases its reservation once and reports the end of any check-out, unless the permit was issued before a recovery or the inputs were readable before redemption

### Requirement: Time limit for a host that loses contact

omniGate SHALL fix an offline limit in each permit. The limit SHALL be at most 60 minutes
for standard work and 15 minutes for a privileged sandbox. Node maintenance SHALL stop when
contact is lost. Work SHALL stop at the earliest of the offline limit, the run deadline,
the lease expiry and the end of the signed copy of the worker record. The host SHALL
measure these limits with a clock that keeps counting during sleep and SHALL check them on
waking before any new action.

#### Scenario: A running host loses contact

- **WHEN** a host that stays awake loses contact with omniGate during a job
- **THEN** standard work stops within 60 minutes, a privileged sandbox within 15 and node maintenance at once

#### Scenario: A laptop sleeps past its limit

- **WHEN** a host sleeps during an attempt for longer than its offline limit
- **THEN** the work stops on waking before any new action runs

### Requirement: Temporary host record for first tests

One temporary host record MAY stand in for a lease on one named host while the
Enrollment Broker cannot issue that host a lease that covers its ring. The host SHALL be the first
workstation, or a host in the managed fleet that the Foundry owner names for its own
first tests. The Foundry owner SHALL approve each record by hand.

The record SHALL name the host, the fingerprint of the host's own key, one copy of one
factory worker with its local ID on that host, the factory instance's private ring, one test
repository, the omniManager version, its start and end, and the reason no lease is
available. It SHALL end within 30 days and SHALL NOT renew itself. omniGate SHALL store
the record and SHALL NOT create, change or extend one. Only the Foundry owner SHALL
create, change or withdraw it.

Wherever this specification or openXfoundry's `foundry-operations` specification checks a
lease or the broker's binding of a worker to a host, omniGate and omniManager SHALL check
the record instead. The permit SHALL bind the record's revision. The host SHALL sign each
redemption with the record's key in place of the host proof. While the record is current, it
and its key SHALL prove the host to an omniGate that runs real work. This SHALL be the only
exception to the rule that such a proof comes from the approved enrollment service. The
record's end SHALL count as the lease expiry. The Foundry owner MAY withdraw a record at any
time, with the same effect as revoking a lease. A record SHALL end when the host holds a
lease that covers its ring.

The record SHALL allow only test attempts and work on the named test repository, with no
protected data. The host SHALL run one automated job at a time, counting jobs from every
source. The record SHALL NOT serve as a lease, authorize a runner registration or permit
a start that the clearing boundary refuses. Its key SHALL be removed from the host when
the record ends.

A host whose last lease was refused, expired or revoked SHALL NOT use a record unless
the approval names that decision and says why it no longer applies.

#### Scenario: The temporary record expires

- **WHEN** a host asks for work or redeems a permit after its record has expired
- **THEN** omniGate refuses it and no job starts until the Foundry owner approves a new record or the host holds a lease that covers its ring

#### Scenario: The record is withdrawn during a job

- **WHEN** the Foundry owner withdraws the record while a job is running
- **THEN** no further input is released, the job stops at the next contact or at its offline limit, whichever is first, and the host receives no new work

#### Scenario: A record is used outside its limits

- **WHEN** a permit is redeemed by another host, with another key or omniManager version, or for another worker, worker copy, repository or ring
- **THEN** omniGate refuses it, releases no input and records the attempt

#### Scenario: Another automated job is running

- **WHEN** a permit reaches a host while a job from any other source is running on it
- **THEN** omniManager does not redeem the permit, nothing starts and no input is released

#### Scenario: A governed host holds a record

- **WHEN** a host that the clearing boundary governs holds a current record but the boundary does not admit the job
- **THEN** the job does not start, because the record replaces only the lease

#### Scenario: A lease was revoked earlier

- **WHEN** a record is approved for a host whose last lease was revoked and the approval does not name that decision
- **THEN** omniGate refuses the record and no job starts

#### Scenario: A lease becomes available

- **WHEN** the Foundry owner is asked for a new record for a host that the Enrollment Broker can lease for its ring
- **THEN** the request is refused and the host enrolls instead

### Requirement: Replaceable launcher

A launcher SHALL deliver a launch request for one attempt to its chosen node
through a versioned contract covering description, launch, observation,
cancellation requests and a list of attempts it still holds. omniGate SHALL use
only a reviewed launcher binding for the host class, identified by version and
digest. Each attempt SHALL keep the launcher it was created with. Delivering the
same attempt again SHALL NOT cause a second start. A launcher SHALL NOT retry
independently, report a stop as confirmed or act as the only record of an
attempt. A missing guarantee or an unavailable launcher SHALL block launch
without falling back to another launcher.

#### Scenario: A launcher delivers the same attempt twice

- **WHEN** a launch request for one attempt reaches the node more than once
- **THEN** one start occurs and later deliveries are refused and recorded

#### Scenario: Launch acknowledgement is lost

- **WHEN** a launcher becomes unreachable after a possible delivery and another launcher is available
- **THEN** omniGate waits for permit expiry or host evidence and neither launcher repeats the attempt

#### Scenario: A launcher cannot list what it holds

- **WHEN** an operator tries to retire a launcher that reports an incomplete list of held attempts
- **THEN** the launcher cannot be retired until every open attempt has a verified end or a recorded decision under the rules for held work

### Requirement: Approved agent, model and spending choices

An approved job MAY request an agent, model and provider. omniGate SHALL accept only
choices allowed by the worker profile, the job's policy and its data rules, and SHALL
record them before launch. They SHALL NOT change during an attempt, and omniManager SHALL
choose only among them. A job SHALL carry a
reference to a key and SHALL NOT carry the key. A key broker outside the sandbox SHALL
use the key without revealing it to the agent. A job using a paid model SHALL have a
spending cap. The cap SHALL cover every attempt of the job. A subscription login SHALL
NOT be used until that provider's terms and the way the login is protected have been
reviewed.

After approval, the factory's credential broker SHALL issue one runtime capability grant
for the job's key. The permit SHALL carry its reference and omniGate SHALL check it
again at redemption. While the host has no contact, the key broker MAY rely on the last
successful check until the grant expires or the offline limit ends, whichever is first.
omniGate SHALL refuse a profile that needs a key other than a model key until a released
rule lets the key broker hold it.

The ring, agent, model, provider, key reference and spending cap SHALL travel in the
approved work order. So SHALL the installation, team and role of a job for a team, and its
subject when it has one. They SHALL NOT travel in extensions that are only descriptive.
omniGate SHALL compare the installation and the subject with the job envelope wherever the
approved work order names them, and SHALL refuse a job in which they differ. The released job
envelope always names a subject. When the work order names none, the envelope's subject SHALL
NOT refuse the job, choose a worker or give access to a record or a memory.

#### Scenario: A job chooses an approved agent and model

- **WHEN** a job requests an allowed agent and model with current skill and behavioral evidence for the exact combination and all other checks pass
- **THEN** the attempt records and uses exactly those choices

#### Scenario: A team job names two subjects

- **WHEN** the approved work order of a job for a team names another subject than the job envelope
- **THEN** omniGate refuses the job before it reserves capacity

#### Scenario: A team job names no subject

- **WHEN** the approved work order of a job for a team names no subject and the job envelope names one, as it always does
- **THEN** the job is not refused for that reason, only a worker without a subject fits it and nothing of that subject's records or memory is opened

#### Scenario: A provider may not see the data

- **WHEN** a job requests a provider that is not approved for its data
- **THEN** it is refused before placement and no other provider is substituted

#### Scenario: A paid job has no cap or an unreviewed login

- **WHEN** a job selects a paid model without a spending cap, or a subscription login that nobody has reviewed
- **THEN** omniGate refuses it before placement

#### Scenario: Contact is lost during agent work

- **WHEN** a host loses contact after its grant was checked at redemption
- **THEN** model calls may continue until the grant expires or the offline limit ends, and then the key broker refuses them

#### Scenario: A profile needs a service key

- **WHEN** a job selects a profile that needs a package feed token or another service key
- **THEN** omniGate refuses it before placement and no key enters the sandbox

### Requirement: Record lookups during a job

An agent MAY ask for a protected record during an attempt only through the action gate
and the xFactory Memory Gateway. The approved work order SHALL name the purpose, the
subjects, the allowed sources and the largest number of lookups. Without that scope no
lookup SHALL be allowed. An agent, a runtime and an action executor SHALL NOT hold a
connection to the gateway or a credential for it.

For each lookup the action gate SHALL check the scope and record the request, and
omniGate SHALL confirm that the attempt is open and its approval current. The gateway
SHALL apply its own rules before it reads a source. A lookup SHALL be refused when the
agent's model provider is not approved for the data. The returned packet SHALL be
bounded, SHALL serve only that attempt and SHALL NOT become worker memory without the
gateway's promotion process. The record of a lookup SHALL hold its source, reason,
decision and packet digest and SHALL NOT hold its content.

A refused or unanswered lookup SHALL return no record. A lookup SHALL NOT change a
record or widen the job. Text in a record SHALL NOT change an instruction, permission
or approval. When consent or approval is withdrawn, further lookups SHALL be refused
and the stop and recovery rules SHALL apply.

omniGate SHALL refuse a profile that needs lookups until this route has been qualified
for that profile and host class. On a governed host, the clearing contract SHALL also
allow input during a job.

#### Scenario: An agent needs a record within its scope

- **WHEN** an agent asks for a record that its work order's scope covers and the gateway permits it
- **THEN** only the permitted packet reaches that attempt and the log shows the source, reason, decision and digest without the content

#### Scenario: An agent asks outside its scope

- **WHEN** an agent asks for another client's record, exceeds the number of lookups or asks after consent was withdrawn
- **THEN** no record is returned, the refusal is recorded and the job is not widened

#### Scenario: The gateway does not answer

- **WHEN** the gateway cannot be reached during a job
- **THEN** the lookup returns nothing and the agent either continues without the record or ends the job and names what is missing

#### Scenario: The route has not been qualified

- **WHEN** a job selects a profile that needs lookups before the route has been qualified
- **THEN** omniGate refuses the job before placement

### Requirement: Isolation matches the risk of the job

Each job except node maintenance SHALL have one isolation level, fixed before placement and
bound to the permit. It is the lowest level at which the job may run. Level 1 is a
container. Level 2 is WSL under its own Windows account. Level 3 is a disposable virtual
machine.

omniGate SHALL set the level with fixed rules that the Foundry owner has approved. When no
rule fits or a fact is missing, the job SHALL wait. The Domain, Tenant and Subject Formen
SHALL then each return a level and a reason, and the highest level SHALL apply. When a layer
is unsure, does not answer or is not yet in service, the Foundry owner SHALL decide.

A job SHALL use level 1 only when it has no administrator rights, no client or other
protected data and no open internet. It MAY run outside code there. A job with
administrator rights SHALL use level 2 only with test data, approved addresses and the
organization's own code or approved packages. A job with protected data or the open
internet SHALL use level 3. So SHALL every other job with administrator rights. When a job
has protected data, its agent SHALL run in a disposable virtual machine of its own, apart
from the one that runs its actions.

An **approved package** is outside code on a list that names its exact version and digest.
Everything it installs SHALL be on the list too. The Domain, Tenant and Subject Formen SHALL
approve each addition, or the Foundry owner while they are not in service.

A decision by the three Formen or the owner on a level SHALL be recorded, SHALL bind the job's
digest and SHALL cover only that job. It SHALL NOT grant any right. An approver MAY raise a
level. An agent, a runtime and a launcher SHALL NOT lower it. The three Formen MAY propose a
new rule, which SHALL take effect only after the Foundry owner approves it.

omniGate SHALL place a job only on an omniNode with current evidence for the job's level or
a higher one. The job SHALL run at a level that the node has evidence for, and the permit
SHALL bind that level too. Level 2 SHALL NOT take outside code that is not an approved
package, even from a level 1 job. When no such node is available the job SHALL wait and
SHALL NOT run at a lower level. The evidence SHALL come from escape tests. The Foundry
owner SHALL approve the tests. A passed result SHALL count only for the setup that was
tested, which includes whether the sandbox could use a network. It SHALL count for at most
30 days.

#### Scenario: A rule sets the level

- **WHEN** a job needs administrator rights and outside code that is not an approved package
- **THEN** the approved rules set level 3 and only a node with current evidence for level 3 can receive it

#### Scenario: An administrator job uses approved packages

- **WHEN** a job with administrator rights uses the organization's own code, listed packages, test data and approved addresses
- **THEN** level 2 applies, and a package that is missing from the list or has another version or digest raises the job to level 3

#### Scenario: Outside code needs no administrator rights

- **WHEN** a job runs outside code with test data, approved addresses and no administrator rights
- **THEN** level 1 applies, and the same job with client data or the open internet gets level 3

#### Scenario: No rule fits the job

- **WHEN** no approved rule fits a job and the Domain, Tenant and Subject Formen answer with levels 1, 3 and 2
- **THEN** level 3 applies to that job alone, the three answers are recorded and the approved rules stay unchanged

#### Scenario: A Forman does not answer

- **WHEN** no rule fits a job and one Forman is unsure or does not answer
- **THEN** the job stays unplaced until the Foundry owner decides the level

#### Scenario: Only a weaker node is free

- **WHEN** a job has level 3 and the only free node supports level 2
- **THEN** the job waits, the reason is visible to the operator and no input is released

#### Scenario: A passed test gets old

- **WHEN** nothing on a node has changed and its last passed escape test for a level is more than 30 days old
- **THEN** the node receives no new job at that level until the tests pass again

#### Scenario: A job needs more than was tested

- **WHEN** a level 1 job needs an approved address and the tests on every free node covered only sandboxes without a network
- **THEN** the job waits and no input is released

#### Scenario: A job runs on a stronger level

- **WHEN** a level 1 job runs outside code that is not an approved package and the free nodes have evidence only for level 2 or level 3
- **THEN** it runs at level 3 on a node with that evidence, never in a container there and never at level 2

#### Scenario: An agent works with protected data

- **WHEN** a job with protected data uses an agent
- **THEN** the agent and its actions run in two separate disposable virtual machines, and a node that cannot provide both does not receive the job

### Requirement: Privileged work stays in a disposable sandbox

Each job SHALL have one approved execution class: standard, privileged sandbox or node
maintenance. The class SHALL be fixed before placement and bound to the permit, and a
runtime SHALL NOT raise it. A privileged sandbox SHALL be disposable and SHALL use
isolation level 2 or 3, as the job's level requires. Administrator rights inside it
SHALL NOT grant access to host files, devices, credentials, container engine controls,
omniManager or a management network. At level 2 the sandbox MAY read the operating
system files that Windows shares with every account, and SHALL NOT change them. Each job
using a sandbox SHALL have its own approval, permit and attempt.

#### Scenario: An agent tries to leave the sandbox

- **WHEN** an agent with administrator rights in a sandbox tries to reach the host or another scope's sandbox
- **THEN** the action is blocked and recorded and the host remains unchanged

#### Scenario: A runtime asks for more rights

- **WHEN** a runtime in a standard attempt requests privileged or maintenance rights
- **THEN** the request is refused and a new approved job is required

### Requirement: Controlled node maintenance

Administrator work on an omniNode SHALL use the node maintenance class and SHALL be limited
to nodes the organization owns and manages. A read-only diagnosis SHALL produce the proposed
repair. The Domain, Tenant and Subject Formen SHALL review it first, and no repair SHALL be
approved until they are in service. The named owner of that group of nodes SHALL then
approve the repair's digest, node, allowed actions and a time window of at most two hours. A
Forman's objection SHALL reach that named owner with the proposal, and that person SHALL
record a reason for approving over it. The proposing agent and the three Formen SHALL NOT
approve it. For a device that an operations factory administers, that factory's named owner
SHALL approve it within the same limit. Rights SHALL end with the job or window, whichever
is earlier. Allowed actions SHALL NOT include omniManager, enrollment identity, security
tools or device management. A governed host SHALL also require a registered clearing
operation for the maintenance.

A diagnosis SHALL also use the node maintenance class and need the approval of the same
named owner. It SHALL NOT need a review by the three Formen, because it changes nothing. Diagnosis
and repair SHALL run on the node itself and SHALL have no isolation level. The node SHALL be
emptied before either one starts. The diagnosis SHALL hold no administrator rights. The
emptied node, approved actions, time window, off-node records and independent check SHALL
take the place of a sandbox for the repair.

#### Scenario: The repair changes after approval

- **WHEN** a repair's digest or requested actions differ from the approval
- **THEN** no administrator rights are granted for the difference until the changed repair has been reviewed and approved again

#### Scenario: A repair skips a step

- **WHEN** a repair was not reviewed by the three Formen, even because they are not in service yet, was approved only by a Forman or asks for more than two hours
- **THEN** no administrator rights are granted

#### Scenario: The node is not eligible

- **WHEN** maintenance targets a node with an open attempt or a personal or community device
- **THEN** neither a diagnosis nor a repair starts and no administrator rights are granted

### Requirement: Independent admission and clearing

The Foundry SHALL preserve the applicable workflow gates, enrollment policy, owner choices,
isolation rules and operation register. Current authority SHALL be rechecked at admission,
permit redemption and acceptance of results. When an approval, consent, lease, qualification
or key grant that an attempt depends on is withdrawn while it runs, omniGate SHALL release
no further input and SHALL request a stop. Once the host has that request, no further action
or model call SHALL run. Without contact, the offline limit SHALL end the work. The attempt
SHALL stay open under the rules for held work until the host proves the stop. On a governed
estate only the designated clearing authority SHALL originate execution, and omniGate SHALL
reach such a host only through the clearing launcher. omniGate, launchers and runtimes SHALL
NOT mint a lease, approve a job, widen a profile, bypass clearing or take a final external
action. Approval to enroll or install SHALL NOT authorize any job. In this version an
attempt SHALL NOT change an external service. It SHALL return its proposed change for a
later approved step.

#### Scenario: An approval is withdrawn during a job

- **WHEN** the approver withdraws a job's approval while the job is running on a connected host
- **THEN** no further input is released, further actions and model calls are refused, the work stops and its capacity stays reserved until the host proves the stop

#### Scenario: Another launcher targets a governed host

- **WHEN** an operator tries to bind a launcher other than the clearing launcher to a governed host class
- **THEN** the binding is refused until the clearing contract permits it

#### Scenario: An operation is outside the register

- **WHEN** a job for a governed host names an operation that the closed register does not contain
- **THEN** the job is refused before an attempt is created and the refusal is auditable

### Requirement: One open attempt per job

omniGate SHALL hold the approval service's single claim on a job. A job SHALL have at most
one open attempt, whatever launcher or runtime created it. An attempt SHALL stay open until
host evidence or a recorded decision closes it. While it is proven that no input arrived, a
refused check-out, a cancellation, a failed check or an expired permit SHALL also close it. A
further attempt SHALL require proof that the earlier one never received its inputs or a
fresh approval.

Without that proof, a further attempt SHALL also wait until the earlier work can no longer be
running. The wait SHALL end when the host proves that the work has ended, or when the last
moment has passed at which the host's time limits let it run. A decision or an approval MAY be
recorded earlier and SHALL NOT shorten the wait.

A job is **finished** once the approval service has recorded its outcome, its cancellation or a
decision to close it. A run SHALL have an outcome only when its work ended by itself, whether it
succeeded or failed. A run that a time limit, lost contact or another outside cause stopped has
no outcome and SHALL NOT finish the job. A finished job SHALL NOT run again. omniGate SHALL issue
no permit for it, and the approval service SHALL refuse every run of it. The approval service
SHALL also refuse a run from anyone who does not hold the job's claim. Doing the work again SHALL
need a new job with its own approval.

An attempt is **held** when its outcome is uncertain. When a person approved the job, only
that person, or a deputy that person has named, SHALL decide whether it may close or run
again. When neither is available any more, the Foundry owner SHALL decide and SHALL record
why. When only agents or services approved the job, the Domain, Tenant and Subject Formen
SHALL decide together. An agent that requested the job or worked on it SHALL NOT take part.
When the three disagree, or one is unsure, does not answer, may not take part or is not yet
in service, the Foundry owner SHALL decide. No other agent, automated client, omniGate or
requester's session SHALL decide a held job. Passing time SHALL raise an alert and SHALL NOT
release capacity, close the job or start another attempt.

The Foundry owner SHALL name another person as deputy. When a held job needs the Foundry
owner's decision, as its approver or in place of others, and the owner is not available, that
deputy SHALL decide and SHALL record why. While there is none, the job SHALL stay held. The
approver's deputy and the Foundry owner's deputy SHALL be named before a governed lane opens.

#### Scenario: The node is cut off after redemption

- **WHEN** a permit was redeemed and both the node and its launcher become unreachable
- **THEN** the attempt stays open, its capacity stays reserved and no launcher or runtime receives a second attempt

#### Scenario: An owner resolves a held job

- **WHEN** evidence cannot settle a held attempt and the approver or named deputy records a decision and reason
- **THEN** the attempt closes with its uncertainty preserved, its capacity stays held until the host question is settled and any later result from it is refused and recorded

#### Scenario: A rerun is approved while the host is cut off

- **WHEN** a host lost contact five minutes ago, its offline limit is 60 minutes and the approver allows another attempt with a fresh approval
- **THEN** the decision is recorded and no further attempt starts until the host proves that its work has ended or its time limits have run out

#### Scenario: The earlier work ends during the wait

- **WHEN** an approved further attempt is waiting and the host proves that the earlier work has ended
- **THEN** the wait is over at once and the further attempt may start after its own checks

#### Scenario: The approver of a held job has left

- **WHEN** evidence cannot settle a held attempt and the person who approved the job has left without naming a deputy
- **THEN** the Foundry owner, or the owner's deputy when the owner is not available, decides and records why the approver could not, and nobody else settles it

#### Scenario: The Foundry owner is not available

- **WHEN** a held job needs the decision of the Foundry owner, who approved it, and the owner is not available
- **THEN** the owner's deputy decides and records why, and without a deputy the job stays held

#### Scenario: Only agents approved a held job

- **WHEN** evidence cannot settle a held attempt whose job was approved only by agents
- **THEN** the three Formen decide with a recorded reason, a disagreement goes to the Foundry owner and another attempt still needs a fresh approval

#### Scenario: One of the Formen worked on the held job

- **WHEN** a held job was approved only by agents and one of the three Formen requested it or worked on it
- **THEN** that Forman takes no part and the Foundry owner decides

#### Scenario: Nobody answers a held job

- **WHEN** an attempt stays held past its alert time
- **THEN** the alert is repeated and the job neither closes nor runs again by itself

#### Scenario: A finished job is asked to run again

- **WHEN** anyone asks for another run of a job whose outcome, cancellation or closing decision has been recorded, even with a fresh approval
- **THEN** omniGate issues no permit, the approval service refuses the run and the work needs a new job

#### Scenario: A time limit stopped the run

- **WHEN** a run stopped at one of its time limits, the host proved that its work has ended and a fresh approval allows another attempt
- **THEN** the job is not finished and the further attempt may start after its own checks

### Requirement: Separate records for a verified, recorded and approved result

omniGate SHALL verify an outcome, the approval service SHALL record it and the owning
domain SHALL approve its use. The three SHALL be separate records. A completed execution
SHALL NOT constitute domain approval or final enforcement. On a governed host, output
SHALL pass clearing's hosted check before omniGate uses it.

#### Scenario: A job finishes and nobody has approved its result

- **WHEN** omniGate has verified an outcome and the approval service has recorded it
- **THEN** the result stays unused until the owning domain approves its use

#### Scenario: A governed host reports directly

- **WHEN** a governed host sends a result to omniGate without clearing's hosted check
- **THEN** omniGate refuses it and uses only the checked result
