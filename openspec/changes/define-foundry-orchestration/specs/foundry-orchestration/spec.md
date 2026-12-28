## Purpose

Allow a factory to replace the launcher or runtime while clients keep using
omniGate. Keep enrollment, proof and execution authority distinct. The
`worker-identity-and-learning` capability holds the rules for omniWorkers.

Three names are used throughout. The **Foundry owner** is the person accountable for this
Foundry and its rules. A **node owner** owns a machine and chooses the rings it serves.
The **approval service** is the part of xMind that records approvals, hands out claims and
records outcomes. Hermes does this today.

## ADDED Requirements

### Requirement: Stable Foundry API

For an opted-in scope, omniGate SHALL expose versioned caller operations for
capability discovery, submission, status, cancellation and evidence. The caller
SHALL use the neutral job envelope and approved domain extensions. omniGate SHALL
authenticate the caller, resolve scope and enforce authorization on each
operation, including reads and repeat requests. Node, worker, launcher and
runtime names, credentials and native task identifiers SHALL NOT be required
inputs and SHALL NOT appear in caller discovery. Discovery MAY list the agents and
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
or cancel a job. An agent or automated client SHALL NOT approve a job it requested.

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

### Requirement: Agent instances belong to one attempt

Each agent instance SHALL be one execution of a bound configuration within
a single authorized attempt. The restricted record SHALL distinguish each
instance by an attempt-scoped ID and link it to the worker, job, node,
configuration, start, termination or unresolved state and evidence.
Multiple instances SHALL share the attempt's reservation, approved action
limits and spending cap. They SHALL NOT create another permit, retry,
independent reviewer or authority. A fixed command SHALL record its digest
and require skill qualification without any agent instance, persona or
behavioral assessment.

#### Scenario: A runtime coordinates two agents

- **WHEN** the approved runtime starts two authorized instances in one attempt for Atlas and requests an unapproved third configuration
- **THEN** two distinct instance records link to one attempt and one budget, the third start is refused and neither instance counts as an independent worker

#### Scenario: One worker completes three different assignments

- **WHEN** Atlas W-127 writes tests with Claude Code instance I-31 for J-17, reviews unrelated code with Codex instance I-52 for J-18 and runs a fixed test command for J-19
- **THEN** three separately authorized attempts and two agent instances remain attributable to one worker, with independently verifiable evidence for the fixed command

### Requirement: Placement and capacity belong to omniGate

omniGate SHALL choose the worker for each attempt and SHALL reserve capacity in
the same transaction that creates the attempt. A launcher or runtime SHALL NOT
choose, change or suggest a binding worker choice. Where a clearing operation
fixes the worker, omniGate SHALL confirm that worker or refuse and SHALL NOT
substitute another. Concurrent placements SHALL respect both the worker limit and
the shared host limit. omniGate SHALL own the attempt record.

omniGate SHALL ask the owning factory to sign out the chosen worker to the chosen node.
It SHALL issue no permit without that check-out, and a saved copy of the worker record
SHALL NOT count as one. When the factory refuses or does not answer, omniGate SHALL close
the attempt as never started and release its reservation once.

#### Scenario: Two claims compete for the last slot

- **WHEN** two jobs concurrently target different workers sharing the last unit of node capacity
- **THEN** at most one reservation succeeds and the other job cannot start against that capacity

#### Scenario: A launcher reports a different node

- **WHEN** a launcher delivers or reports an attempt on a node other than the one omniGate chose
- **THEN** the permit cannot be redeemed there, no input is released and the mismatch is recorded

#### Scenario: Clearing has already fixed the worker

- **WHEN** a registered operation names one worker and that worker is unavailable
- **THEN** the job waits or is refused and no other worker receives it

#### Scenario: The factory refuses the check-out

- **WHEN** omniGate has reserved capacity and the factory's record shows the worker signed out to another node
- **THEN** no permit is issued, no input is released and the reservation is released once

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

#### Scenario: A new configuration is tested

- **WHEN** an approved test attempt runs a configuration that has no behavioral evidence yet
- **THEN** omniGate waives only that evidence, the permit and spending cap still apply and the configuration stays unqualified until the evidence is accepted

#### Scenario: Real work is marked as a test

- **WHEN** a test attempt names a real repository, client data or a use for its output other than evidence
- **THEN** omniGate refuses it before reserving capacity

### Requirement: Scoped worker location and availability

omniGate SHALL distinguish a worker profile, an enrolled omniWorker, its omniNode
and its execution environment. An authorized operator lookup SHALL distinguish
the broker's worker-to-host binding from the last reported host and observation
time. Eligibility SHALL require a currently authorized binding, fresh matching
health, a compatible and qualified profile, an isolation level at least as high as
the job's, policy and remaining capacity on both worker and host. A role name, label, runner count or launcher
report alone SHALL NOT establish readiness.

A factory worker SHALL have at most one active node binding. The worker
MAY remain idle with no binding. Concurrent claims from different hosts
SHALL block new placement and permit redemption for that worker until
all conflicting execution authority is resolved. A copied persona,
wallet reference or skill release SHALL NOT create a second qualified
worker or an independent reviewer.

omniManager SHALL manage local workers, request lease renewal, report
authenticated health and enforce local limits. The factory SHALL map its
worker to an authorized node, installation where applicable, host-local
worker ID and broker revision. A location change SHALL block new starts
until any open attempt is resolved, the old location can no longer execute
and a new binding and owner decision are verified. A move SHALL NOT copy
the old permit, lease, sandbox or grant.

#### Scenario: Local IDs repeat or a worker changes hosts

- **WHEN** two hosts each report local worker W1 or a reassignment leaves an old location unresolved
- **THEN** omniGate distinguishes the full bindings and refuses placement for any worker with an ambiguous or stale mapping

#### Scenario: Two nodes claim Atlas

- **WHEN** node A loses contact during an unresolved attempt and node B reports a binding for the same factory worker W-127
- **THEN** neither host receives a new start or inputs, unresolved capacity stays held and both reports remain linked to one worker while the old authority and attempt are reconciled

#### Scenario: Two workers share a node

- **WHEN** one installation lease covers two workers and only one has the requested profile and sufficient capacity
- **THEN** the operator lookup identifies the shared node and both workers and only the eligible worker may receive the job

#### Scenario: Health and enrollment disagree

- **WHEN** an authorized worker reports a different host or its last observation exceeds the applicable freshness limit
- **THEN** omniGate withholds the assignment, reports the discrepancy and keeps the broker's binding intact

#### Scenario: A QA worker is online

- **WHEN** the only available worker has a browser QA profile and a caller requests a general CI job
- **THEN** the request has no eligible worker and does not expand the enrolled worker's scope

### Requirement: Host-redeemed start permit

omniGate SHALL issue one expiring, single-use permit per attempt. It SHALL bind the
recovery number, job, attempt number, factory worker reference, node, lease and binding
revision, qualified skill and profile references, policy, input digests, runtime
capability grant reference, check-out and worker version, launcher, ring, class,
isolation level, sandbox if any, remaining allowance, start deadline, run deadline and
offline limit. It SHALL bind the digest of the approved work order. That work order
SHALL name every allowed action and network address and SHALL identify the fixed command
or the approved openBot, runtime and agent configurations as applicable. For agent work
it SHALL bind the persona and applicable behavioral evidence references. It SHALL also
bind any selected procedure releases and context decisions for this attempt.

omniManager SHALL check the local worker mapping and redeem the permit before receiving
usable inputs or starting work. It SHALL authenticate as the bound host with a
short-lived host proof, issued by the Enrollment Broker, that names the host, lease and
permit. At redemption omniGate SHALL recheck approval, any required clearing admission
record, ring membership and selection, consent, lease revision, isolation evidence,
check-out, capability grant, qualifications and reservation. A lease renewal that
changes neither host, worker nor profile SHALL NOT invalidate a permit. A failed check
SHALL release no input.

omniManager SHALL journal its intent before redemption and the attempt number
before a start. It SHALL refuse a number equal to or lower than the highest it has
journaled for that job, except to resume its own entry that never started. A launch
request SHALL NOT carry usable inputs, credentials or instructions. The job account
SHALL NOT be able to alter or bypass the check.

On a governed host the clearing boundary delivers its sealed request before redemption.
Until its contract keeps inputs unreadable until then, work with sensitive inputs SHALL NOT
use that route. For other work on that route, an unredeemed permit SHALL NOT prove that no
input arrived, and only host evidence or a recorded decision SHALL close the attempt.

#### Scenario: Permission changes after launch

- **WHEN** the node owner withdraws consent, the approval is withdrawn or the broker revokes the lease after launch but before redemption
- **THEN** redemption fails, no input is released, nothing starts and the refusal is recorded

#### Scenario: A permit is misused

- **WHEN** a permit is replayed, has expired or is presented by a different host
- **THEN** omniGate refuses it without releasing any input and records the attempt to use it

#### Scenario: The answer to a redemption is lost

- **WHEN** the bound host repeats the same redemption with the same one-time value before it reports a start and before the permit expires
- **THEN** omniGate returns the same answer and only one start is possible

#### Scenario: A work order changes after approval

- **WHEN** one allowed action or address in a work order differs from the approved digest
- **THEN** openBot refuses the work order, or omniManager refuses it for a fixed command, and nothing starts

#### Scenario: A launch arrives without a valid permit

- **WHEN** a launcher contacts a node with a missing, superseded or already redeemed permit
- **THEN** omniManager starts nothing

#### Scenario: Files arrived before redemption

- **WHEN** clearing delivered a job's files to a governed host and the permit then expires unredeemed
- **THEN** the attempt stays open until host evidence or a recorded decision closes it

#### Scenario: A permit expires unredeemed

- **WHEN** a permit passes its expiry with no redemption recorded, even though the launcher is unreachable
- **THEN** omniGate closes the attempt as never started and releases its reservation once, unless the permit was issued before a recovery or the inputs were readable before redemption

### Requirement: Time limit for a host that loses contact

omniGate SHALL fix an offline limit in each permit. The limit SHALL be at most 60
minutes for standard work and 15 minutes for a privileged sandbox. Node maintenance
SHALL stop when contact is lost. Work SHALL stop at the earliest of the offline limit,
the run deadline and the lease expiry. The host SHALL measure these limits with a
clock that keeps counting during sleep and SHALL check them on waking before any
new action.

#### Scenario: A laptop sleeps past its limit

- **WHEN** a host sleeps during an attempt for longer than its offline limit
- **THEN** the work stops on waking before any new action runs

### Requirement: Temporary host record for first tests

One temporary host record MAY stand in for a lease on one named host while the
Enrollment Broker cannot issue that host a lease that covers its ring. The host SHALL be the first
workstation, or a host in the managed fleet that the Foundry owner names for its own
first tests. The Foundry owner SHALL approve each record by hand.

The record SHALL name the host, the fingerprint of the host's own key, one factory
worker with its local ID on that host, the factory instance's private ring, one test
repository, the omniManager version, its start and end, and the reason no lease is
available. It SHALL end within 30 days and SHALL NOT renew itself. omniGate SHALL read
the record and SHALL NOT create, change or extend one.

Wherever this specification checks a lease or the broker's binding of a worker to a
host, omniGate and omniManager SHALL check the record instead. The permit SHALL bind the
record's revision. The host SHALL sign each redemption with the record's key in place of
the host proof. The record's end SHALL count as the lease expiry. The Foundry owner MAY
withdraw a record at any time, with the same effect as revoking a lease.

The record SHALL allow only test attempts and work on the named test repository, with no
protected data. The host SHALL run one automated job at a time, counting jobs from every
source. The record SHALL NOT serve as a lease, authorize a runner registration or permit
a start that the clearing boundary refuses. Its key SHALL be removed from the host when
the record ends.

A host whose last lease was refused, expired or revoked SHALL NOT use a record unless
the approval names that decision and says why it no longer applies.

#### Scenario: The temporary record expires

- **WHEN** a host asks for work or redeems a permit after its record has expired
- **THEN** omniGate refuses it and no job starts until the Foundry owner approves a new record or the host holds a lease

#### Scenario: The record is withdrawn during a job

- **WHEN** the Foundry owner withdraws the record while a job is running
- **THEN** no further input is released, the job stops at the next contact or at its offline limit, whichever is first, and the host receives no new work

#### Scenario: A record is used outside its limits

- **WHEN** a permit is redeemed by another host, with another key or omniManager version, or for another worker, repository or ring
- **THEN** omniGate refuses it, releases no input and records the attempt

#### Scenario: Another automated job is running

- **WHEN** a permit reaches a host while a job from any other source is running on it
- **THEN** omniManager does not redeem the permit, nothing starts and no input is released

#### Scenario: A governed host holds a record

- **WHEN** a host that the clearing boundary governs holds a current record but the boundary does not admit the job
- **THEN** the job does not start, because the record replaces only the lease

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
- **THEN** the launcher cannot be retired until every open attempt has a verified end or a recorded owner decision

### Requirement: Replaceable agent runtime

For an agent attempt, omniManager SHALL start openBot through a versioned local contract
that carries the inputs, approved work order, limits, an output location and a stop
signal. openBot SHALL refuse a work order whose digest differs from the redeemed permit.
It SHALL then run the approved agent runtime with its instructions, limits, a stop
signal and connections to the gate and key broker. A fixed command without an agent MAY
use a plain sandbox. omniManager SHALL then make the same digest check before it starts
the command. Before each agent start, openBot SHALL verify that the actual components
match the approved configuration. A mismatch SHALL prevent that start. openBot SHALL use
safeBot for standard agent work and dangerBot only for the authorized privileged class.
A change of class SHALL require a new approved job. The gate SHALL receive an opaque
attempt-scoped worker reference and verified limits. No sandbox or agent SHALL receive a
reusable credential, lease, permit or control-service credential. The runtime SHALL
return a finish class and outputs with digests. The worker profile SHALL name the
approved runtime by version and digest, and a caller SHALL NOT choose its version. An
agent or model request SHALL follow the requirement for agent, model and spending
choices. A runtime SHALL NOT receive a lease, a permit, or a credential for omniGate,
the approval service, the Enrollment Broker or a launcher. It SHALL NOT start work on
another node. A runtime that cannot honor the domain overlay required by a worker class
SHALL be refused for that class. Changing the runtime SHALL require a new qualification
of the affected profile and SHALL NOT require new enrollment.

An action executor is the component inside the sandbox that runs approved
operations for an omniWorker. It MAY run without its original control
service. In that case the external action gate SHALL replace all permission
checks and audit records of that service before qualification. The executor
SHALL be built from pinned source whose license permits this use and SHALL
require no vendor license key or connection. The gate SHALL fail closed.
An agent SHALL reach the executor only through the gate. Built-in command
and file tools SHALL be disabled or pass through the gate. Refuse a runtime
that can do neither. A hook that can be skipped or that fails open SHALL NOT satisfy
this rule. The key broker SHALL refuse tools that run at the model provider unless
the work order allows them.

The agent runtime and the action executor SHALL run in separate isolated
environments. The executor's environment SHALL reach only the addresses named in the
approved work order. It SHALL NOT reach the gate, the key broker or any service on its
host, through any of the host's addresses. The runtime's environment SHALL hold no
workspace, key or host folder and SHALL reach only the gate and key broker
connections opened for its attempt. Both rules SHALL apply to every execution class
except node maintenance, which has its own controls. At isolation levels 2 and 3 the agent
runtime SHALL run outside the Windows account or virtual machine that holds the action
executor.

A program that the executor runs SHALL NOT be able to control the executor. It
SHALL NOT change the executor's settings or access checks, or send it commands.
openBot SHALL confirm this in every attempt before the first action. When it
cannot, no action SHALL run.

Executor and gate logs SHALL be treated as sensitive. They
SHALL be readable only by those allowed to read the job's evidence and SHALL NOT be
sent to a shared log or a vendor.

#### Scenario: A standard or privileged tool asks for worker credentials

- **WHEN** an agent in safeBot or dangerBot requests the worker's reusable credentials or tries to reuse a reference in another attempt
- **THEN** the gate refuses the operation and no reusable credential or start permit enters tool inputs, outputs or snapshots

#### Scenario: The runtime changes for a worker profile

- **WHEN** an approved replacement runtime is qualified for a profile while an attempt is running
- **THEN** the running attempt keeps its original runtime, new attempts use the replacement and the worker keeps its identity and any still-valid enrollment

#### Scenario: A runtime cannot enforce a required permission

- **WHEN** a worker class requires an overlay rule that the selected runtime does not support
- **THEN** placement is refused before capacity is reserved or any input is released

#### Scenario: A runtime reaches outside its attempt

- **WHEN** a runtime tries to contact a control service, use another worker's workspace or start work on another node
- **THEN** the host blocks the action and records it with the attempt

#### Scenario: An action executor runs without its product's server

- **WHEN** a qualified action executor runs while its product's control service is absent
- **THEN** the attempt completes and every requested action has a decision recorded by the action gate

#### Scenario: An action executor's source or license is unclear

- **WHEN** a proposed action executor has no available source, unclear license terms or a vendor license check
- **THEN** its profile is not qualified and no job is placed on it

#### Scenario: The action gate is unavailable or bypassed

- **WHEN** the gate cannot decide or record an action, or an agent calls the action executor directly
- **THEN** the action does not run

#### Scenario: An agent uses its own command tool

- **WHEN** an agent tries to run a command with a tool built into the agent
- **THEN** the command passes through the action gate with a recorded decision or does not run

#### Scenario: A sandbox tries to reach its host

- **WHEN** a program started by an allowed command connects to the gate, the key broker, a service on any of the host's addresses or an address outside the work order
- **THEN** the connection fails

#### Scenario: A program tries to control the executor

- **WHEN** a program started by an allowed command tries to change the executor's settings or access checks, or to send it a command
- **THEN** the executor refuses and still accepts actions only from the gate

#### Scenario: The executor's protection cannot be confirmed

- **WHEN** openBot cannot confirm before the first action that the executor refuses such a program
- **THEN** no action runs and the attempt reports why

#### Scenario: The agent runtime looks for another way out

- **WHEN** an agent runtime tries to open a workspace file, a host folder or any connection other than its gate and key broker
- **THEN** the attempt fails and no project file or key is exposed

#### Scenario: A command contains private text

- **WHEN** an action executor or the gate logs a command and a user without access to the job's evidence requests that log
- **THEN** the request is refused and the text appears in no shared log

### Requirement: Approved agent, model and spending choices

An approved job MAY request an agent, model and provider. omniGate SHALL accept only
choices allowed by the worker profile, the job's policy and its data rules, and SHALL
record them before launch. They SHALL NOT change during an attempt. A job SHALL carry
a reference to a key and SHALL NOT carry the key. A key broker outside the sandbox
SHALL use the key without revealing it to the agent. A job using a paid model SHALL
have a spending cap. Before each call the broker SHALL set aside the most that call can
cost and SHALL refuse a call that could pass the cap. A call whose cost is unknown SHALL
be charged in full. The cap SHALL cover every attempt of the job. Each permit SHALL
carry only the amount left, and an attempt with unknown usage SHALL count as having
spent its full allowance. A subscription login SHALL NOT be used until that provider's terms
and the way the login is protected have been reviewed.

After approval, the factory's credential broker SHALL issue one runtime capability grant for
the job's key. The permit SHALL carry its reference and omniGate SHALL check it again at
redemption. While the host has no contact, the key broker MAY rely on the last successful
check until the grant expires or the offline limit ends, whichever is first. omniGate SHALL
refuse a profile that needs a key other than a model key until a released rule lets the key
broker hold it.

The ring, agent, model, provider, key reference and spending cap SHALL travel in fields that
the job's approval covers. They SHALL NOT travel in extensions that are only descriptive.

#### Scenario: A job chooses an approved agent and model

- **WHEN** a job requests an allowed agent and model with current skill and behavioral evidence for the exact combination and all other checks pass
- **THEN** the attempt records and uses exactly those choices

#### Scenario: A provider may not see the data

- **WHEN** a job requests a provider that is not approved for its data
- **THEN** it is refused before placement and no other provider is substituted

#### Scenario: Spending reaches the cap

- **WHEN** the next model call could take the job past its spending cap
- **THEN** the broker refuses that call and the attempt reports the cap as the reason

#### Scenario: Contact is lost during agent work

- **WHEN** a host loses contact after its grant was checked at redemption
- **THEN** model calls may continue until the grant expires or the offline limit ends, and then the broker refuses them

#### Scenario: A profile needs a service key

- **WHEN** a job selects a profile that needs a package feed token or another service key
- **THEN** omniGate refuses it before placement and no key enters the sandbox

#### Scenario: A later attempt inherits the remaining cap

- **WHEN** an earlier attempt spent part of the job's cap or its usage is unknown
- **THEN** the next permit carries only the amount left and a larger cap needs a new approval

### Requirement: Cost records outside the runtime

omniManager SHALL return measured usage for each attempt, by agent and model
where available, and omniGate SHALL keep it with the attempt. Missing or estimated
figures SHALL be marked. A runtime's own analytics SHALL NOT be the only cost record.

#### Scenario: The runtime is replaced

- **WHEN** a worker profile moves to another runtime
- **THEN** earlier cost records remain readable and new attempts record the same fields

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

### Requirement: New workloads use worker profiles

A new kind of work SHALL be added as a qualified worker profile without changing the
caller API or launcher contract. Work that uses no agent SHALL follow the same
permit, limit, record and result rules. A new operation on a governed host SHALL
still require clearing registration.

#### Scenario: A test job has no agent

- **WHEN** an approved build or test job runs a fixed command with no agent
- **THEN** it uses the same permit, limits and result record as an agent job

### Requirement: Isolation matches the risk of the job

Each job except node maintenance SHALL have one isolation level, fixed before placement
and bound to the permit. Level 1 is a container. Level 2 is WSL under its own Windows
account. Level 3 is a disposable virtual machine.

omniGate SHALL set the level with fixed rules that the Foundry owner has approved. The rules
SHALL consider the job's rights, the origin of its code, its data, its network access
and its credentials. When no rule fits or a fact is missing, the job SHALL wait. The
Domain, Tenant and Subject layers of the xFactory Foremen SHALL then each return a
level and a reason, and the highest level SHALL apply. When a layer is unsure, does not
answer or is not yet in service, the Foundry owner SHALL decide.

A job SHALL use level 1 only when it has no administrator rights, no client or other
protected data and no open internet. It MAY run outside code there. A job with
administrator rights SHALL use level 2 only with test data, approved addresses and the
organization's own code or approved packages. A job with protected data or the open
internet SHALL use level 3. So SHALL every other job with administrator rights.

An **approved package** is outside code on a list that names its exact version and digest.
Everything it installs SHALL be on the list too. The xFactory Foremen SHALL approve each
addition, or the Foundry owner while they are not in service.

A decision by the Foremen or the owner on a level SHALL be recorded, SHALL bind the
job's digest and SHALL cover only that job. It SHALL NOT grant any right. An approver
MAY raise a level. An agent, a runtime and a launcher SHALL NOT lower it. The Foremen
MAY propose a new rule, which SHALL take effect only after the Foundry owner approves
it.

omniGate SHALL place a job only on an omniNode with current evidence for the job's
level or a higher one. The evidence SHALL come from escape tests with the node's exact
operating system, isolation software, image and omniManager versions. A change to any
of them, or expired evidence, SHALL remove the level until the tests pass again. When
no such node is available the job SHALL wait and SHALL NOT run at a lower level.

omniManager SHALL run the escape tests on its node as a test attempt, and omniGate SHALL
judge the results. The Foundry owner SHALL approve the tests. A passed result SHALL count
for at most 30 days.
The tests for every level SHALL treat the code in the sandbox as hostile. They SHALL try to
reach the host, another sandbox and the agent runtime.

At level 2, the Windows account SHALL be a standard account that serves one sandbox at
a time. It SHALL hold no other work or credential and SHALL NOT be able to open the
files of another account or of omniManager. Limits on network access SHALL be enforced
outside WSL. The escape tests SHALL show that one account's WSL cannot reach another's.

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

- **WHEN** no approved rule fits a job and the Domain, Tenant and Subject Foremen answer with levels 1, 3 and 2
- **THEN** level 3 applies to that job alone, the three answers are recorded and the approved rules stay unchanged

#### Scenario: A Foreman does not answer

- **WHEN** no rule fits a job and one Foreman is unsure or does not answer
- **THEN** the job stays unplaced until the Foundry owner decides the level

#### Scenario: Only a weaker node is free

- **WHEN** a job has level 3 and the only free node supports level 2
- **THEN** the job waits, the reason is visible to the operator and no input is released

#### Scenario: A node's software changes

- **WHEN** an update changes a node's WSL version after its escape tests passed
- **THEN** the node receives no new level 2 job until the tests pass again

#### Scenario: A passed test gets old

- **WHEN** nothing on a node has changed and its last passed escape test for a level is more than 30 days old
- **THEN** the node receives no new job at that level until the tests pass again

### Requirement: Privileged work stays in a disposable sandbox

Each job SHALL have one approved execution class: standard, privileged sandbox or
node maintenance. The class SHALL be fixed before placement and bound to the
permit, and a runtime SHALL NOT raise it. A privileged sandbox SHALL be
disposable and SHALL use isolation level 2 or 3, as the job's level requires.
Administrator rights inside it SHALL NOT grant access to host files, devices,
credentials, container engine controls, omniManager or a management network.
At level 2 the sandbox MAY read the operating system files that Windows shares
with every account, and SHALL NOT change them.
omniGate SHALL record each sandbox's owner, scope, node, recipe digest, limits,
expiry, state and snapshot digests, and SHALL reserve its capacity until
destruction is proven. Each job using a sandbox SHALL have its own approval,
permit and attempt. A snapshot SHALL be verified before reuse, SHALL NOT contain
credentials and SHALL NOT be used outside its scope. A reusable snapshot SHALL be
rebuilt from the approved recipe by a builder that runs no agent.

#### Scenario: Several jobs build and use one sandbox

- **WHEN** a privileged job works out a recipe, an agent-free builder rebuilds the sandbox from the approved recipe, a separate check verifies its snapshot and standard test jobs then use it
- **THEN** each test starts in a fresh copy of the verified snapshot under its own permit and the sandbox capacity is charged to the node once

#### Scenario: An agent tries to leave the sandbox

- **WHEN** an agent with administrator rights in a sandbox tries to reach the host or another scope's sandbox
- **THEN** the action is blocked and recorded and the host remains unchanged

#### Scenario: A sandbox expires

- **WHEN** a sandbox reaches its expiry while a job is using it
- **THEN** no new job may use it, the running job is stopped and capacity is released once only after the host proves destruction

#### Scenario: A runtime asks for more rights

- **WHEN** a runtime in a standard attempt requests privileged or maintenance rights
- **THEN** the request is refused and a new approved job is required

### Requirement: Controlled node maintenance

Administrator work on an omniNode SHALL use the node maintenance class and SHALL be
limited to nodes the organization owns and manages. A read-only diagnosis SHALL produce
the proposed repair. The xFactory Foremen SHALL review it first, and no repair SHALL be
approved until they are in service. The named owner of that group of nodes SHALL then
approve the repair's digest, node, allowed actions and a time window of at most two
hours. A Foreman's objection SHALL reach the owner with the proposal, and the owner
SHALL record a reason for approving over it. The proposing agent and the Foremen SHALL
NOT approve it. For a device that an operations factory administers, that factory's
named owner SHALL approve it within the same limit. Before rights are granted, omniGate
SHALL stop placement on the node and confirm that no attempt is open, and omniManager
SHALL isolate other work's data and credentials and record a recovery method. Rights
SHALL end with the job or window, whichever is earlier. Activity records SHALL leave the
node as they are produced. Allowed actions SHALL NOT include omniManager, enrollment
identity, security tools or device management. The node SHALL stay out of service until
a check that runs off the node, independent of the repair agent, passes. A governed host
SHALL also require a registered clearing operation for the maintenance.

Diagnosis and repair SHALL run on the node itself and SHALL have no isolation level. The
diagnosis SHALL hold no administrator rights. The emptied node, approved actions, time
window, off-node records and independent check SHALL take the place of a sandbox for the
repair. The key broker for this work SHALL run off the node, so that an administrator there
cannot read a key.

#### Scenario: An approved repair succeeds

- **WHEN** an emptied node completes an approved repair within its window and the independent check passes
- **THEN** administrator rights have ended, the records exist off the node and placement may resume

#### Scenario: The repair changes after approval

- **WHEN** a repair's digest or requested actions differ from the approval
- **THEN** no administrator rights are granted for the difference until a person approves it

#### Scenario: A repair skips a step

- **WHEN** a repair was not reviewed by the Foremen, even because they are not in service yet, was approved only by a Foreman or asks for more than two hours
- **THEN** no administrator rights are granted

#### Scenario: The node is not eligible

- **WHEN** maintenance targets a node with an open attempt or a personal or community device
- **THEN** no administrator rights are granted

#### Scenario: Records stop or verification fails

- **WHEN** off-node records stop during a repair or the independent check fails afterward
- **THEN** administrator rights end and the node receives no work until it is rebuilt or verified

### Requirement: Independent admission and clearing

The Foundry SHALL preserve the applicable workflow gates, enrollment policy,
owner choices, isolation rules and operation register. Current authority SHALL be
rechecked at admission, permit redemption and acceptance of results. On a
governed estate only the designated clearing authority SHALL originate execution,
and omniGate SHALL reach such a host only through the clearing launcher. omniGate,
launchers and runtimes SHALL NOT mint a lease, approve a job, widen a profile,
bypass clearing or take a final external action. Approval to enroll or install
SHALL NOT authorize any job. In this version an attempt SHALL NOT change an external
service. It SHALL return its proposed change for a later approved step.

#### Scenario: Another launcher targets a governed host

- **WHEN** an operator tries to bind a launcher other than the clearing launcher to a governed host class
- **THEN** the binding is refused until the clearing contract permits it

#### Scenario: An operation is outside the register

- **WHEN** a job for a governed host names an operation that the closed register does not contain
- **THEN** the job is refused before an attempt is created and the refusal is auditable

### Requirement: Durable submission and exclusive attempts

omniGate SHALL bind each submission to an authenticated scope, operation identifier and
immutable request digest. An authorized identical retry SHALL return the existing
receipt. Changed content under the same identity SHALL conflict. omniGate SHALL hold the
approval service's single claim on a job. A job SHALL have at most one open attempt,
whatever launcher or runtime created it, and attempt numbers SHALL only increase. An
attempt SHALL stay open until host evidence, a refused check-out, an expired permit that
proves no input arrived or a recorded decision closes it. A further attempt SHALL
require proof that the earlier one never received its inputs or a fresh approval.

A held attempt SHALL track two questions separately. Capacity SHALL be released only
when the host proves that the work has ended, or when the Foundry operator takes a lost
host out of service. When a person approved the job, only that person, or a deputy that
person has named, SHALL decide whether it may close or run again.

When only agents or services approved the job, the Domain, Tenant and Subject layers of the
xFactory Foremen SHALL decide together. When they disagree, or one is unsure, does not
answer or is not yet in service, the Foundry owner SHALL decide. An agent that requested the
job or worked on it SHALL NOT take part. No other agent, automated client, omniGate or
requester's session SHALL decide a held job. Passing time SHALL raise
an alert and SHALL NOT release capacity, close the job or start another attempt. A
deputy SHALL be named before a governed lane opens.

#### Scenario: Submit response is lost

- **WHEN** a client repeats an identical accepted request and then changes the payload under the same operation identifier
- **THEN** the first retry returns the original job and the changed retry conflicts without a second attempt

#### Scenario: The node is cut off after redemption

- **WHEN** a permit was redeemed and both the node and its launcher become unreachable
- **THEN** the attempt stays open, its capacity stays reserved and no launcher or runtime receives a second attempt

#### Scenario: An owner resolves a held job

- **WHEN** evidence cannot settle a held attempt and the approver or named deputy records a decision and reason
- **THEN** the attempt closes with its uncertainty preserved, its capacity stays held until the host question is settled and any later result from it is refused and recorded

#### Scenario: Only agents approved a held job

- **WHEN** evidence cannot settle a held attempt whose job was approved only by agents
- **THEN** the three Foremen layers decide with a recorded reason, a disagreement goes to the Foundry owner and another attempt still needs a fresh approval

#### Scenario: Nobody answers a held job

- **WHEN** an attempt stays held past its alert time
- **THEN** the alert is repeated and the job neither closes nor runs again by itself

### Requirement: Cancellation and trustworthy results

Cancellation SHALL be idempotent. omniGate SHALL distinguish a request to stop
from a confirmed stop and SHALL accept confirmation only from host evidence or an
unredeemed permit. It SHALL retain capacity until release is proven safe.

On a host outside the governed estate, omniManager SHALL report results directly to
omniGate. On a governed host, output SHALL pass clearing's hosted check before omniGate
uses it. omniGate SHALL verify an outcome, the approval service SHALL record it and the
owning domain SHALL approve its use. The three SHALL be separate records. Before
verifying an outcome omniGate SHALL verify the attempt number, original worker, host
binding, qualified profile, tools, scope, input and output digests, current authority
and required evidence. It SHALL preserve an audit record of late, duplicate or
conflicting outcomes without repeating effects. A completed execution SHALL NOT
constitute domain approval or final enforcement.

#### Scenario: Cancellation races completion

- **WHEN** a cancellation is pending and the host reports completion
- **THEN** a single verified outcome records the ordering or the attempt stays held, with both events preserved

#### Scenario: A closed attempt presents a result

- **WHEN** a result carries a closed or lower attempt number or evidence from a different worker
- **THEN** the result cannot alter the accepted state, release an active reservation or authorize any downstream action

#### Scenario: A launcher claims the work finished

- **WHEN** a launcher reports completion and the host has reported nothing
- **THEN** omniGate records an observation and the job does not complete

#### Scenario: A governed host reports directly

- **WHEN** a governed host sends a result to omniGate without clearing's hosted check
- **THEN** omniGate refuses it and uses only the checked result

### Requirement: Recovery from lost or restored records

After a restore, failover or journal loss that may have removed records, the
affected service SHALL start frozen. It SHALL raise a recovery number held outside its
database and SHALL reject permits issued under a lower number. It SHALL compare
independent records before reopening and SHALL hold every job it cannot account for. A
missing redemption record from the affected period SHALL NOT prove that an attempt
never started. A host that has lost its journal SHALL leave service until it has been
checked.

#### Scenario: omniGate returns to an earlier state

- **WHEN** omniGate is restored to a time before a permit was redeemed
- **THEN** it starts frozen, the earlier permit is refused and no further attempt starts until the job is accounted for

#### Scenario: A host loses its journal

- **WHEN** a rebuilt host without its journal receives an earlier launch request
- **THEN** nothing starts and the host stays out of service until it has been checked

### Requirement: Controlled replacement and rollback

A launcher change and a runtime change SHALL be separate operations and SHALL NOT
be combined for the same scope. Each SHALL freeze new launches, account for every
open attempt, change the binding and run a canary before reopening. The canary SHALL be
a test attempt and the only new launch during the freeze. A freeze SHALL
NOT block results, cancellations or health reports. Open attempts SHALL keep their
original launcher and runtime. Rollback SHALL follow the same steps and SHALL NOT
restore earlier database contents. A change SHALL preserve enrollment, audit
history, authorization checks and caller-visible behavior. Qualification SHALL
exercise two independent launchers and two independent runtimes in every
combination through the same client and compare effects against independent
observations. A test double alone SHALL NOT qualify a live deployment. The clearing
launcher MAY be exercised in a separate test runner group. That SHALL NOT qualify a
governed host.

#### Scenario: Change the launcher while a job is running

- **WHEN** an attempt is running and an approved launcher change takes effect for its host class
- **THEN** the attempt finishes under its original launcher, new attempts use the new one and runtime, profile and lease records are unchanged

#### Scenario: Roll back with an uncertain attempt

- **WHEN** a binding returns to its earlier launcher or runtime while an attempt under the replacement has an uncertain outcome
- **THEN** only new attempts use the restored binding, the uncertain attempt stays held and its evidence remains available

#### Scenario: Freeze during live work

- **WHEN** an operator freezes launches while attempts are running
- **THEN** no new attempt launches except the canary of an approved change, and results, cancellations and health reports are still accepted

#### Scenario: Compare every combination

- **WHEN** the same synthetic workload and fault schedule run against each launcher and runtime pair in separate test environments
- **THEN** every pair preserves the expected public outcomes, refusal reasons, evidence requirements and start counts
