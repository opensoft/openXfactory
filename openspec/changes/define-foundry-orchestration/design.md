## Context

[The proposal](proposal.md) asks how a factory can change the way it runs work
without changing its clients, enrolling machines again or losing job history.

An earlier version of this draft put one replaceable "orchestration provider"
behind omniGate. That slot covered two different jobs. Getting an attempt onto
a machine is one. Running the agents that do the work is the other. This version
gives each its own contract and keeps the decisions between them in omniGate.

The [naming baseline in PR #1392](https://github.com/opensoft/openXfactory/blob/f4a2fefc4f34e4b2e3286b989039d1d9e7c2b60c/docs/product-naming-and-terminology.md#the-foundry)
places the Foundry inside xMuscle. This design calls the local host manager
**omniManager** and uses **omniWorker** for the persistent digital worker. The naming
record still has to add both meanings. Older installer and service names stay intact. This
draft deploys no service.

**Where the rules and the code live.** The
[ratified component layout](../split-factory-components/design.md) keeps shared rules and
releases in openXfactory. The Foundry is built in openXfoundry, which only xMuscle selects.
openXfoundry already replays the Rings attempt examples offline. This draft is reviewed
here because omniGate, openBot, the Enrollment Broker and every factory follow parts of it.
The owner still decides which rules move to openXfoundry's own specification.

**Names used here.** The **Foundry owner** is the person accountable for this Foundry and
its rules. A **node owner** owns a machine and chooses the rings it serves. Where this
design says "the owner" without a machine, it means the Foundry owner. **Hermes** is the
approval service in use today. The rules say "approval service", so that another product
can take its place. **Formen** is the short name for the xFactory Foremen, which are the
Domain, Tenant and Subject layers that Hermes runs.

### What the sources establish

The pilot is in a private repository, so this table describes it without a link.

| Question | Evidence | Consequence |
| --- | --- | --- |
| What puts a job on a governed machine? | The [single-door requirement](../add-clearing-dispatch-boundary/specs/clearing-dispatch-boundary/spec.md) lets one clearing repository originate execution, converging on one workflow path per runner group. | The clearing workflow is the first **launcher**. No other launcher may reach a governed host until that contract is amended. |
| What does Omnigent run? | The pilot starts Omnigent with an agent file, inside a container that something else started. | Omnigent is an **agent runtime**. The inspected revision shows no Omnigent scheduler or server. |
| Is there scheduling logic to wrap? | The pilot has only a simple matching step for testing. | Treat it as a pilot fixture. omniGate defines placement. |
| Who else needs a launcher? | The [enrollment successor in PR #1389](https://github.com/opensoft/openXfactory/pull/1389) enrolls no general runner on personal or managed Connect devices. | Those devices need a launcher that does not depend on a runner service. |
| Where may a worker run? | The released [lease](../../../contracts/worker-enrollment/worker-lease.schema.yaml) names one worker and one runner on a host. PR #1389 proposes one lease per installation with a set of workers. | Several workers on one node depend on that successor. |
| Who defines attempts and capacity? | [Omnigate Rings](../../../specs/051-omnigate-ring-contracts/data-model.md) defines `attempt`, `reservation`, `control` and `receipt`. The [headless profile](../../../specs/050-headless-factory-profile/contracts/profile.md) defines recovery after an uncertain send. | Follow the headless recovery rules. omniGate keeps its own attempt record, and every attempt names its ring. |

These are source observations. They give no assurance that a particular node is
enrolled, reachable, healthy or authorized today.

### Communication and execution

**openAgent** is the collaboration service within **xMesh**. A person can ask
an agent to investigate a failing test. **agentRooms** checks who can read the
thread and keeps its history. **agentTower** finds the selected session and
routes a notification by reference. The agent can answer without starting a job.

If someone decides to rerun the test, an authorized client submits the
approved job to **omniGate** through the normal workflow. The Foundry checks
the worker and its host independently of who answered the question. The
eligible worker may be on a different machine.

```mermaid
flowchart TB
    accTitle: Discussion and execution use separate paths
    accDescr: Under xMesh, the openAgent service connects a room to an interactive session through agentRooms and agentTower. A separate authorized job request goes through workflow gates to omniGate in the Foundry. No message starts work.
    person["Person or app"]
    client["Job client"]
    subgraph mesh["xMesh"]
        subgraph service["openAgent"]
            rooms["agentRooms<br/>Room access"]
            tower["agentTower<br/>Session routing"]
            rooms -->|Reference| tower
        end
        checks["Workflow gates<br/>Approved scope"]
    end
    person <-->|Conversation| service
    tower -->|Notification| session["Agent session<br/>Local adapter"]
    client <-->|Job and status| checks
    checks <-->|Authorized request| gate["omniGate<br/>The Foundry"]
    style mesh fill:#f0faf9,stroke:#247770,color:#104a45
    style service fill:#d8f1ed,stroke:#247770,color:#104a45
    style gate fill:#fff0da,stroke:#a46621,color:#60370b
```

| Participation on one device | What qualifies it | What the other system can infer |
| --- | --- | --- |
| Conversation only | An authorized room participant or a registered session with a permitted adapter | No worker, lease or available capacity follows from presence. |
| Execution only | An enrolled host and an eligible worker with a current lease, health and capacity | No room membership or interactive session is required for the job. |
| Both | The two sets of checks pass independently | A session can disconnect while a worker stays healthy. An online session cannot restore a revoked worker lease. |

A job reference shared in a room still requires a fresh access check when
opened. Keep private messages out of job records and restrict results to
authorized readers. A notification, acknowledgement or reply is never a
start permit or proof of completion. A session registered for conversation
holds no right to submit, approve or cancel a job. When a session and a worker
share a device, they use separate accounts, agent profiles and credentials.
**openAgent** handles conversations. The proposed **openBot** contains actions inside an authorized attempt.

The [openAgent architecture](https://github.com/opensoft/openAgent-spec/blob/4df9ce3caf5c22edc7b5a29f5d6da9cd34a4ec36/docs/architecture.md)
defines session routing and room membership. This proposal specifies what
the Foundry may infer from them. It introduces no dependency on a running
chat service for submission, cancellation or recovery.

## Goals / Non-Goals

**Goals.** Replace a launcher without touching agents. Replace an agent runtime
without touching enrollment, placement or launch. Keep one caller contract, one
record of each attempt and one place that decides where work runs. Let the
machine itself refuse work that is no longer authorized. Give agents that need
administrator rights a safe place to use them. Run any approved kind of work, with
its agent, model, keys and cost under control.

**Outside this change.** Deploying omniGate, enrolling hardware, choosing a production
launcher or runtime, admitting a new clearing operation, enabling maintenance on a real
node, and running one attempt across several nodes. Concurrent placement of the same
worker on multiple nodes is also outside this change. Each needs its own decision.
Worker identity, persona, memory, learning, tests and review belong to the [worker
draft](../define-worker-identity-and-learning/proposal.md). Wallet checks belong to a
separate draft, which waits for openAgent's ID proposal. The ID that other organizations
can check is designed in openAgent.

## Decisions

### 1. Use two replaceable parts with omniGate between them

A **launcher** gets one attempt onto one node. It answers "did this attempt
reach the machine?" An **agent runtime** does the work inside an attempt that
has already started. It answers "what did the agents produce?"

```mermaid
flowchart TB
    accTitle: The Foundry with a replaceable launcher and a replaceable agent runtime
    accDescr: omniGate matches qualified worker skills to the job, checks authority and asks a launcher to deliver one attempt. The node's omniManager redeems a permit and starts openBot for the selected omniWorker. The runtime is replaceable. Results return through omniManager.
    hermes["Hermes<br/>Job authority"]
    mesh["xMesh<br/>Job client"]
    broker["Enrollment<br/>Broker"]
    record["Factory record<br/>Qualifications"]
    gate["omniGate<br/>Check eligibility"]
    launch["Launcher<br/>Clearing or pull"]
    host["omniManager<br/>on omniNode"]
    atlas["omniWorker<br/>Atlas · W-127"]
    bot["openBot<br/>Action checks"]
    runtime["Agent runtime<br/>Omnigent or other"]
    tool["Instance I-31<br/>Configuration A"]
    mesh <-->|Job and evidence| gate
    hermes <-->|Claim| gate
    broker -->|Binding| gate
    record -->|Qualification| gate
    gate -->|Request| launch
    launch --> host
    host <-->|Permit and results| gate
    host -->|Starts work for| atlas
    atlas -->|Uses| bot
    bot -->|Starts| runtime
    runtime -->|Runs harness| tool
    classDef swap fill:#fff0da,stroke:#a46621,color:#60370b
    classDef core fill:#e0f5f3,stroke:#247770,color:#104a45
    class launch,runtime swap
    class gate,host,bot core
    style atlas fill:#ffebc7,stroke:#a46621,color:#60370b
```

| Part | Owns | Must never | Replaceable |
| --- | --- | --- | --- |
| Hermes | Approval, one claim per job, one accepted outcome | Choose a node, launcher or runtime | Outside this change |
| omniGate | Admission, placement, capacity, attempts, permits and event history | Approve work, issue leases or take a final external action | No |
| Launcher | Delivering a launch request for one attempt to its chosen node | Choose the node, hand over inputs early, retry alone or hold the only record | Yes |
| Clearing | The required check for every governed host | Be skipped or replaced as if it were only a launcher | No. A governed host needs it whichever launcher delivers the work. |
| omniWorker | Assigned work, a persistent factory identity, skills and attributable history | Qualify itself or inherit rights from a tool | Each attempt names one worker. |
| omniManager | Local worker health, renewal requests, permit redemption, isolation, limits, journal and results | Issue a lease or start work on a launcher's word alone | The host enforces the contract for all its workers. |
| openBot | Action checks, key use and the sandbox for one attempt | Approve work, raise its own rights or take work from anyone but omniManager | Yes, by qualifying a new worker profile. Each profile pins one release. |
| Agent runtime | Coordination of agent instances within one attempt | Reach Hermes, the broker, omniGate or a launcher | Yes |
| Harness | The model loop, context assembly and requests for permitted actions | Choose its own authority, approve an action or change the pinned model | Yes, after qualification |
| Enrollment Broker | Issuing, renewing and revoking leases | Know which launcher or runtime is in use | Outside this change |

**Alternative considered: one provider slot.** A runner service and Omnigent
would then implement the same contract. Swapping one for the other would replace
the way a machine is reached with a program that needs a machine already running.
Each would have to imitate the half it does not do.

### 2. Keep placement and attempts in omniGate

#### Worker identity and skills

The factory identifies the worker. The domain specifies the skills,
tests each configuration once and withdraws qualifications. The factory
approves each worker to use a qualified configuration. omniGate checks both
for each assignment.

The [worker draft](../define-worker-identity-and-learning/design.md) holds those
rules. It also defines the
[five terms](../define-worker-identity-and-learning/design.md#five-definitions-for-atlas)
used below. They are worker identity, persona, worker profile, agent configuration
and agent instance. Both drafts use Atlas W-127 as the example.

#### One worker across three jobs

```mermaid
flowchart TB
    accTitle: Atlas W-127 across three separate jobs
    accDescr: Atlas has one factory history. Job J-17 runs Claude Code with configuration A. Job J-18 reviews unrelated code with Codex under configuration B. Job J-19 runs a fixed command without an agent. Each job has its own approval and attempt.
    atlas["Atlas · W-127<br/>One worker"]
    a["J-17 · Write tests<br/>Configuration A"]
    b["J-18 · Review<br/>Configuration B"]
    c["J-19 · Run tests<br/>Fixed command"]
    ai["Instance I-31<br/>Claude Code"]
    bi["Instance I-52<br/>Codex"]
    cmd["Command digest<br/>No agent"]
    history["Atlas's history<br/>Three outcomes"]
    atlas --> a & b & c
    a --> ai
    b --> bi
    c --> cmd
    ai & bi & cmd --> history
    classDef config fill:#e0f5f3,stroke:#247770,color:#104a45
    classDef run fill:#edf1ff,stroke:#5269a7,color:#1d3157
    class a,b,c config
    class ai,bi,cmd run
    style atlas fill:#ffebc7,stroke:#a46621,color:#60370b
```

In `J-18` Atlas reviews **unrelated** code. If independent review is
required for `J-17`, using Codex, a different voice or another instance
cannot make Atlas independent. In `J-19` the fixed command needs its own
skill evidence, permit, limits and result. It has no persona or model to
test. The three jobs need no shared session or common host.

A worker may be idle with no running process, wallet or location. Its
display name can change and a retired factory ID remains reserved.

A runtime may coordinate several instances for one approved attempt.
The work order fixes the allowed set of configurations, roles and limits
up front. Every instance stays on that node, shares the attempt's budget
and receives no additional rights. Record each instance under the same
attempt. A new instance cannot stand in for a retry or a second attempt.

#### Location and external references

The owning factory and worker ID identify Atlas for assignment and history lookup. The
caller still needs permission for either operation. A separate draft will cover wallet
checks. Where a tool is a certified agent holder, changes to its declared composition
revoke its affected grants immediately. Fresh Foundry qualification cannot restore those
grants. Atlas keeps `W-127`. Refuse any profile whose required checks are unavailable.

The [candidate enrollment design](https://github.com/opensoft/openXfactory/blob/7f050ac31c8837fc726b313809e97fad2399d628/openspec/changes/add-ring-enrollment-binding/design.md#decisions)
makes worker IDs local to a host. Two hosts may each have `W1`. A factory
must explicitly link its worker to a verified broker binding. Never join
on a display name or bare local ID. Require one unambiguous current location
for placement. Before moving Atlas, settle or hold existing attempts, block
new starts, prove the old location can no longer execute and obtain the new
owner and broker decisions. Keep Atlas unavailable while any attempt is
unresolved. No lease, permit, sandbox or job authority moves with Atlas.

**If two nodes report Atlas.** A second report cannot create another
worker or grant another assignment. Hold new starts, reconcile the known
attempts and verify which binding can still execute. A disconnected node
is unresolved until the existing recovery rules establish the outcome.
Two authorized instances on one node can contribute to the same attempt.
They cannot count as independent reviewers of each other.

A future design could let the same worker perform different jobs on several
nodes at once. That would need separate, revocable job and host bindings,
aggregate worker limits, isolated inputs, conflict checks and a way to
reconcile simultaneous learning proposals. It would still be one worker.
An independently accountable copy needs a new factory ID and its own
qualification. This draft retains **one active location per worker**.

#### Placement and evidence

omniGate picks the worker and reserves its capacity in one transaction. If a
replaceable part did this, changing that part would mean migrating capacity and
history. Where a clearing operation already fixes the worker, omniGate confirms
that worker and never substitutes another.

Each fact has one owner.

| Fact | Owner | Rule |
| --- | --- | --- |
| Approval and its withdrawal | Hermes | omniGate reads the current decision before launch and again when the permit is redeemed |
| Claim on a job | Hermes | One claim per job, held by omniGate. Workers and launchers do not claim jobs. |
| Worker identity and history | Owning factory | Keep [one record](../define-worker-identity-and-learning/design.md#where-the-worker-record-lives) of the worker's version, check-out, configuration approvals, approved memory references and attempts. omniGate asks it live for every check-out. |
| Context for this attempt | Memory Gateway under the source's policy | Issue bounded context and audit its use. The factory binds the packet to this attempt. |
| Skill procedures | Domain library maintainers | Publish reviewed releases and withdrawal records. Qualification remains separate. |
| Persona, profile and qualification policy | Domain | Check revisions, accepted configurations, independent evidence, scope, expiry and withdrawal. |
| Attempt, reservation, permit and events | omniGate | At most one open attempt per job |
| Permission to use a key | The key's owner approves. The factory's credential broker issues one grant per job. | The permit carries the grant's reference. The key itself stays in the key broker. |
| Spending balance | omniGate, from openBot's reported usage | Each permit carries only what is left. Unknown usage counts as spent. |
| Worker and host health | omniManager reports, omniGate judges | An old report blocks placement. |
| Node limits and consent | Node owner, applied by omniManager | omniGate may use less than the limit and never more. |
| Ring membership, terms and device selection | Rings records | omniGate reads them before placement and again when the permit is redeemed. |
| Isolation level of a job | omniGate, from rules the owner approves | The Foremen decide when no rule fits. See [decision 9](#match-the-isolation-to-the-risk). |
| Isolation levels a node supports | omniManager reports versions, omniGate judges the test evidence | Missing or expired evidence means the node does not support that level. |
| Lease and permitted workers | Enrollment Broker | omniGate reads. It never writes or extends a lease. |
| Clearing decision and dispatch record | Clearing repository | omniGate keeps a reference and never edits the record |
| What started on the node | omniManager journal | Settles uncertainty when a launcher cannot answer |
| Verified outcome | omniGate | The right attempt, host, digests and evidence |
| Recorded outcome | Hermes | One per job, reported only by the claim holder |
| Approved use of the result | Owning domain | A separate decision after the outcome is recorded |

omniGate keeps its own attempt and reservation records. They use the Rings states:
offered, reserved, running, terminated and reclaimed. Every attempt names
[exactly one ring](#rings-apply-from-the-first-job). The records hold
three more things.

- **Attempt number.** Number attempts upward within a job. omniManager
  checks the worker and node binding as well as the number. Refuse a number
  equal to or lower than the highest in its journal, except to resume its own
  entry that never started. A repeated delivery can report the attempt's
  state but cannot start it again. Hold conflicting evidence.
- **One open attempt per job.** Keep an uncertain attempt open until its
  end is proven or the designated owner records a resolution under decision
  7. A later attempt needs proof of no input release or a fresh approval.
  Closing a record alone cannot make an unresolved host safe to reuse.
- **Execution record.** Record the factory worker reference, node binding,
  skill and qualification references, profile and policy revisions, launcher,
  class, input digests and approved work order digest. Pin the runtime,
  openBot, sandbox and approved set of agent configurations where applicable.
  Keep the persona revision, voice settings and observed instance records
  with the evidence. For a fixed command record its digest instead.
  Preserve verification references and the actual result with that attempt.

#### Test attempts come before evidence

Some checks need evidence that only a run can produce. An agent setup must pass its tests
before it may work, and those tests need the real setup. A **test attempt** solves this. It
is approved for one piece of evidence and skips only the check for that evidence.

| A test attempt may test | What accepts the evidence |
| --- | --- |
| The skill and behavior of a configuration | The [worker draft](../define-worker-identity-and-learning/design.md#who-accepts-the-evidence) |
| A node's isolation | omniGate, with tests that the Foundry owner approved |
| A node's readiness for a ring | The Rings rules |
| A changed launcher or runtime | The change's own canary check |

It uses only inputs made for the test and no protected data. The permit, limits, spending
cap and records apply as usual. Its output never counts as work.

#### Rings apply from the first job

A **ring** is an approved source of work with a steward, members, terms and data
limits. The ratified [Rings rules](../add-omnigate-rings/proposal.md) apply to every
node and job that omniGate runs, starting with the first workstation. A factory that
uses only its own machines still has one ring. It is the private ring that each factory
instance gets by default.

Before a node receives work from a ring, it needs all of these.

| Needed | Purpose |
| --- | --- |
| An owner with a verified account and a current membership in that ring | Membership alone never enables a machine. |
| A device plan with total limits, hours and the ring's share | omniGate reserves capacity against the device and the ring together. |
| Separate consent to install and to run work | Agreeing to one never implies the other. |
| The publisher's signed installer | The node owner can verify what is installed. [xFactory-Installer](../add-omnigate-rings/design.md#migration-plan) owns it, and the Rings handoff lists that work as deferred. |
| A passed, harmless test job for that ring and worker profile | It proves the route before real work uses it. It runs as a [test attempt](#test-attempts-come-before-evidence). |

omniGate refuses a job whose ring is missing or not selected on the node. It never
moves a job to another ring. A lane that omniGate does not run stays as it is, and
needs its ring before stage 6.

This adds work before the first job can run, and the first workstation waits for the
signed installer. In return, another owner can join later without a change to the job
records.

**The first workstation has no lease.** The [Rings boundary rule](../add-omnigate-rings/specs/omnigate-rings/spec.md)
requires one that is current, and leases issued today carry no ring rights. The
[enrollment successor in PR #1389](https://github.com/opensoft/openXfactory/pull/1389) proposes a lease that does. Until it is released, a
[temporary host record](#the-temporary-host-record) takes the lease's place in that
rule too. The [temporary host record draft](../add-temporary-host-record/proposal.md)
carries this exception. Stage 3 cannot start before it is ratified.

### 3. Let the host redeem a permit before it receives anything

A launch request carries references to an attempt and its permit. It carries no
usable inputs, credentials or instructions. omniManager redeems the permit
to receive the work.

1. omniGate creates the attempt and reservation together. It then asks the owning
   factory to sign the worker out to that node, and issues the **permit** once the
   factory agrees. A refusal closes the attempt and frees the capacity. The
   short-lived, single-use permit binds the job and attempt to the worker, its version
   and check-out, node, lease and binding revision, approved execution record, key
   grant, remaining spending allowance, deadlines and expiry. It carries the digest of the **approved work order**, which lists
   every allowed action and network address, and the current recovery number.
2. The launcher delivers the launch request to that node.
3. omniManager checks the local worker mapping, lease, owner limits and
   journal. It journals its intent, then asks the Enrollment Broker for a
   **host proof**. The proof lasts a few minutes and names the host, lease and
   permit. omniManager uses it to redeem the permit.
4. omniGate rechecks approval, any clearing admission record, ring membership,
   consent, reservation, binding, isolation level and skill evidence. For agents, recheck behavioral
   qualification for each bound configuration. Recheck any bound memory
   packet, access decision and skill release. Reject stale, missing,
   revoked or mismatched evidence before releasing inputs. A renewal
   that keeps the same host, worker and profile
   leaves the permit valid. A changed binding does not.
5. omniManager journals the attempt before starting openBot for an agent
   job or the authorized fixed command. openBot refuses a work order whose digest
   differs from the permit's. It checks actual components against the
   bound configurations before starting an instance. omniManager
   checks the work order and command digests for a fixed command.
   The work order carries an opaque
   worker reference scoped to this attempt. The host retains the full
   mapping. The action gate enforces the intersection of job, profile,
   class and owner limits.
6. On a host outside the governed estate, omniManager reports directly to
   omniGate. On a governed host, the result passes clearing's hosted check first.
   Verify the original execution record against the returned evidence and
   recheck current authority. Preserve a late or refused outcome in the
   restricted audit history.

If the answer to a redemption is lost, the same host may ask again with the same
one-time value. It gets the same answer until it reports a start or the permit
expires.

A permit that expires without redemption proves the attempt never received its
inputs, even if the launcher is unreachable. This holds only where inputs stay
unreadable until redemption, and only for permits issued since the last recovery.
A redeemed permit with no result means the work may have run. Decision 7 covers
that case.

On a governed host, work still crosses as the [sealed bounded
request](../add-cpc-clearing-boundary/specs/clearing-dispatch-boundary/spec.md) the
clearing contract defines. The permit binds that request's digest. Clearing writes a
small **admission record** before any host job starts, and omniGate checks it at
redemption. Work with sensitive inputs waits until the clearing contract keeps them
unreadable before redemption. Other work may use this route before then. Its files can
arrive without a redemption, so an expired permit does not prove that nothing was
received. The attempt stays open until the host's evidence closes it.

Where a runner service delivers the launch, the host makes this check before any
job step runs. A runner service can offer a
[pre-job hook](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/run-scripts)
for this purpose. The account that runs jobs must be unable to change or bypass
the check.

#### Recover from a restored or lost record

A restored database can forget that a permit was used. A **recovery number**, kept
outside omniGate's database, prevents a second start.

1. After a restore, a switch to another copy or a lost host journal, start frozen.
2. Raise the recovery number. Every permit issued under a lower number is refused.
3. Compare omniGate's records with host journals, Hermes and clearing.
4. Hold every job that cannot be accounted for. Then reopen.

A host that has lost its journal leaves service until it has been checked.

### 4. Keep the launcher contract small

| Operation | Guarantee | If no answer arrives |
| --- | --- | --- |
| `describe` | Contract versions, host classes served, cancel and lookup support, health | Treat as unavailable and launch nothing |
| `launch` | Delivering the same attempt again never causes a second start. `declined` means nothing was delivered. | Unknown. Wait for the permit to expire or be redeemed. |
| `observe` | Reports what it saw for one attempt, with time and reference | Unknown |
| `cancel` | Reports that a request was made. Never reports that work stopped. | Unknown. The host still stops the work. |
| `list_owned` | Every attempt it still holds, or a statement that the list is incomplete | The launcher cannot be retired |

An operator binds a launcher to a **host class** through a reviewed record that
names its version, digest, expiry and withdrawal status. omniGate never falls
back to another launcher by itself.

| Launcher | How work reaches the node | Where it may be used |
| --- | --- | --- |
| Clearing workflow | The clearing repository's workflow requests the governed runner | Governed hosts, for operations in the closed register |
| Host pull | omniManager asks omniGate for its next launch over an outbound connection | Hosts outside the governed estate. Governed hosts only after a clearing amendment. |

The two are independent implementations. That makes them a fair test of the
contract and gives an estate a second route when a runner service is unavailable.

### 5. Keep the runtime contract local to the node

omniManager starts openBot under one local contract. openBot starts the runtime
under a second, smaller one.

| omniManager gives openBot | openBot returns |
| --- | --- |
| A read-only input directory and an empty output directory | Output files with a manifest of digests |
| The approved work order, with an attempt reference, worker class, allowed actions and addresses, configuration digests, instructions, domain overlay and expected outputs | A finish class of completed, refused, failed, stopped, unknown or cleanup failed, with instance evidence |
| Limits for time, processor, memory, storage and network | Usage it can measure |
| A stop signal with a grace period | Exit within the grace period, or the host ends it |

openBot gives the runtime its instructions, roles, limits, a stop signal and two
connections: the action gate and the key broker. The runtime works on project files
only through the gate.

Keep reusable credentials, host credentials, leases and permits outside
the sandbox and all tool inputs. A trusted
openBot gate receives the verified limits and an attempt reference.
The agent cannot use that reference to act for Atlas outside the attempt.
When authority ends, stop the affected work, deny further actions and
keep unresolved capacity held. The credential rule below governs key use.

- **Selection.** A job asks for a skill and a worker class. The worker
  profile names the approved runtime. A job may also ask for an agent and model
  from the approved lists below. It cannot choose the machine or launcher.
- **Omnigent's role.** Omnigent divides the work of one attempt among agents,
  runs their checks and assembles the result. The
  [domain overlay](../../../contracts/omnigent/README.md) still supplies worker
  classes, permissions and prompts. A runtime that cannot honor the overlay a
  worker class requires is refused for that class.
- **Changing runtimes.** The new runtime applies to new attempts. The affected
  worker profile must be qualified again. Its enrollment and lease stay as they
  are.
- **More than one node.** In this version an attempt runs on one node. A runtime
  cannot start work elsewhere. A later change may let a runtime return a request
  for a child job, which would pass through admission like any other job.

#### Run agents inside openBot

[openBot](https://github.com/opensoft/openBot) is the planned product that
contains an agent's work on a node. It has two bots inside it. **safeBot** runs the
standard class and **dangerBot** runs the privileged classes in decisions 9 and 10.
Its first release is for machines the organization owns.

omniManager starts openBot for one attempt. openBot then starts the approved
runtime under the contract above. Changing the runtime leaves openBot alone.
Updating openBot means qualifying the worker profile again.

The **omniWorker** uses openBot as a tool. Claude Code and Codex are
examples of **agent harnesses**. The runtime can be Omnigent or a single
command that starts one agent. An **action executor** carries out each
permitted operation inside the action sandbox.

| Part | Job |
| --- | --- |
| Agent runtime | Coordinates the instances authorized for this attempt |
| Harness | Assembles approved instructions and context, invokes the model through the broker and requests actions through the gate |
| Action gate | Checks and records each requested action before the action executor runs it |
| Key broker | Uses model keys for the agent without revealing them, and stops at the spending cap |
| Action executor | Runs allowed commands, file changes and browser actions inside the sandbox |

The runtime and the action executor run in **separate isolated environments**. The
gate and key broker run outside both.

| Environment | Holds | Can reach |
| --- | --- | --- |
| Runtime, with its agents | Instructions only. No project files, keys or host folders. | The action gate and key broker for this attempt |
| Action executor | The attempt's copy of the project | Only addresses named in the work order. Not the gate, key broker or host. |

If the gate cannot decide or record, the action does not run. The agent cannot call
the action executor directly. Agents such as Claude Code and Codex also bring their
own command and file tools. Those tools must be turned off or routed through the
gate. A runtime that cannot do either is refused for that profile. The separation
gives the guarantee. A hook that can be skipped, or that lets an action run when it
fails, does not count. The key broker also refuses tools that run at the model
provider, unless the work order allows them.
Programs started by an allowed command are not checked one by one, so the executor's
environment and network limits must contain them. Nor may such a program control the
executor by changing its settings or access checks, or by sending it commands.
openBot confirms this in every attempt before the first action.

This separation costs an extra environment for each attempt. Agents also lose their
built-in tools, which may lower the quality of their work. Measure that in the first
trial.

Two rules apply to every execution class except node maintenance, which works on the host
itself and has [its own controls](#10-treat-node-maintenance-as-a-separate-rare-job-type):

- **No environment can reach the host's network services.** Blocking the internet is
  not enough, because the host's own addresses may still answer. The runtime's gate
  and key broker connections are the only exceptions.
- **Executor and gate logs are sensitive.** They can contain the text of commands. Only
  people allowed to read the job's evidence may read them, and they never go to a
  shared log or a vendor.

safeBot starts from the Apache 2.0 source of OpenSandbox. openBot and dangerBot are
the organization's own designs. None has been qualified for use yet.

An action executor from another product may run without its original server
only if the gate replaces every safety check that server performed. Build
the executor from pinned source with clear license terms. Require no vendor
license check. The executor cannot schedule, approve or record jobs on
behalf of the factory.

#### Choose the agent and model for a job

A job may request an agent and a model or let the profile supply defaults.
The agent choice identifies an approved harness option. It cannot select a
worker or a running instance. Resolve the options to exact, qualified
combinations before reserving capacity. Two individually allowed choices
may still form an untested pair. Record and freeze the set for the attempt.

| The approved job may state | Rule |
| --- | --- |
| Agent, such as Claude Code or Codex | An allowed harness in a qualified configuration for that worker profile |
| Model and provider | From the list approved for the job's data |
| Key reference | Names a key the job may use. Never contains the key. |
| Spending cap | Required for paid models. The key broker enforces it. |
| Sandbox recipe or snapshot | From the job's own scope |

- **API keys** stay in the key broker. Prefer a short-lived key limited to one job.
  The released [worker credential rule](../../specs/credential-contracts/spec.md)
  instead puts a long-lived key in the job's environment, where an agent could read
  it. That rule must change before an openBot profile is qualified. A
  [separate draft](../add-broker-held-model-credential/proposal.md) carries the change.
- **Other service keys**, such as a package feed token, have no approved route yet. The
  key rule covers model keys only, so omniGate refuses a profile that needs another key.
- **Permission to use a key** is one grant per job, issued by the factory's credential
  broker after approval. If the host loses contact, the last successful check counts until
  the grant or the offline limit ends.
- **One spending cap covers the whole job.** Each permit carries only what is left.
  An attempt with unknown usage counts as having spent its full allowance. Before
  each call the broker sets aside the most that call can cost and refuses a call
  that could pass the cap.
- **Subscription logins** may not work through a broker or allow unattended use.
  Each provider needs its own review before one is used. The first agent uses an
  API key held in the key broker.
- **Data.** A provider that is not approved for the job's data is refused before
  placement. There is no automatic switch to another provider.

#### Track what each attempt costs

The key broker measures usage by attempt, agent and model where a provider reports
it. omniManager returns those totals with the result, and omniGate keeps them
with the attempt. Omnigent may add detail and analysis. Its figures do not replace
this record, so cost history survives a runtime change. Mark missing or estimated
costs as such.

#### Look up protected records during a job

Protected records include client files and patient data. An agent may find partway
through a job that it needs one it was not given. It may then ask the
[Memory Gateway](../../specs/memory-gateway/spec.md). The gateway already returns
only a bounded packet after its own checks. This design adds the way to ask from
inside an attempt.

1. **Approve the scope first.** The work order names the purpose, the people or clients
   concerned, the allowed sources and the largest number of lookups. Without a scope
   there are no lookups.
2. **Ask through the action gate.** The gate checks the request against the scope and
   records it. omniManager carries it to the factory's trusted integration, which
   calls the gateway. The agent has no connection to the gateway and no credential for it.
3. **Check every request.** omniGate confirms that the attempt is still open and
   approved. The gateway checks purpose, consent, source and redaction before it reads
   anything. The agent's model provider must be approved for that data.
4. **Return only what is permitted.** The packet comes back through the gate. It is for
   this attempt only and never becomes the worker's memory by itself.
5. **Keep a record without the content.** Record who asked, why, which source, the
   decision and the packet's digest.

A refused or unanswered lookup returns no record. The agent continues without it, or
ends the job and names what is missing. A lookup cannot change a record or widen
the job. A record outside the scope needs a new approval. Text inside a record is
information and never an instruction or a permission. If consent is withdrawn, further
lookups are refused and the stop rules in decision 7 apply.

This route must be designed in detail, built and tested before any agent uses it.
Until then omniGate refuses a profile that needs it, and approved records are gathered
before the job starts. The first workstation uses no protected data. A governed host
also needs the clearing contract to allow input during a job.

#### Support any workload through profiles

A new kind of work adds and qualifies a worker profile. It does not change the
launcher, omniGate or the caller API.

| Workload | Runs | Typical needs |
| --- | --- | --- |
| Coding | An agent | A repository copy and no merge rights |
| Build and test | A fixed command, with no agent | A clean Linux or Windows environment |
| Browser or desktop | An agent with a display | A temporary profile and limited addresses |
| Simulation | A model or program | Processor, memory and approved data |
| Environment building | dangerBot | A privileged sandbox |

Work without an agent uses the same permit, limits and records. On a governed host,
each new operation still needs its own entry in the clearing register.

Existing `omnigent` keys in the domain stack and overlay schemas keep their names
and meaning. Renaming them would break released consumers for no gain.

### 6. Separate what callers see from what operators see

The names below describe proposed operations. Publish a versioned OpenAPI
description and examples at realization. Preserve the
[scoped job envelope](../../../contracts/hermes-runtime/hermes-job-envelope-v2.schema.yaml)
and domain overlays inside a request.

| Caller operation | Input | Caller sees |
| --- | --- | --- |
| `capabilities` | Authorized scope and supported versions | Operations, limits and available capabilities. No worker, launcher or runtime names. |
| `submit` | Operation ID, job reference, envelope digest and input references | Job ID, receipt and current state, or a refusal |
| `status` | Job ID | State, attempts, last observation and permitted next action |
| `cancel` | Job ID, operation ID, expected revision and reason | The recorded request and, separately, the confirmed end |
| `evidence` | Job ID and optional attempt | Authorized output references, digests and review status |

| Operator operation | Answers |
| --- | --- |
| `workers` | Which skills and qualifications are current? Which binding and observation locate this worker? Can it take the job? Return reasons and references only in the operator's permitted scope. |
| `bindings` | Which launcher serves each host class, and which runtime serves each profile? |
| `freeze` | Stop new launches for a scope. Results, cancellations and health reports stay open. |
| `outstanding` | Which attempts are still open, on which node, launcher and runtime? |

Every unsuccessful answer has one of three classes. **Refused** means do not
retry. **Retry** means nothing happened. **Unknown** means something may have
happened, so read the status and do not submit new work.

Authenticate independently of the payload and resolve scope before looking up a
receipt. Identical retries return the original receipt. Changed content under
the same operation ID conflicts.

### 7. Join enrollment and health, then hold what is uncertain

Use the broker's binding to answer where a worker is authorized to run. Join the
latest authenticated observation for the same worker. A different host, a stale
report or a missing authority blocks placement and says why. A health report
cannot move a binding.

**Worked example.** Node N has one lease covering two workers. W1 has a Linux CI
profile and W2 a simulation profile. Four processor units remain. Job J1 needs
three. omniGate places it on W1 and reserves three units. A two-unit simulation
now waits even though W2 is idle. The operator view shows the shared node and
the reason. This example implies no real machine, policy or job.

| Situation | Action |
| --- | --- |
| Permit unredeemed at expiry | Close the attempt as never started. A new attempt may follow after fresh checks. |
| Launcher silent, permit redeemed | Ask omniManager. Its journal and report decide. |
| Launcher and node both unreachable after redemption | Hold the job and its capacity. Do not retry. |
| Hold cannot be resolved by evidence | The person who approved the job, or a named deputy, decides with a recorded reason. If only agents approved it, the Formen decide. The record keeps the uncertainty. |
| Cancellation requested | Refuse later redemption. If already redeemed, wait for the host to prove the stop. |
| Result from a closed or lower-numbered attempt | Refuse it, record it and change nothing else |
| Lease or approval withdrawn during work | Release no further input, request a stop and keep the audit record |

A hold asks two separate questions.

| Hold | Question | Who settles it | Proposed alert |
| --- | --- | --- | --- |
| Capacity | Is the work still running? | omniManager, from its journal after a restart. If the host is gone, the Foundry operator takes it out of service. | 24 hours |
| Outcome | May the job close or run again? | The person who approved it, or a deputy they have named. If only agents approved it, the Formen. | 1 hour, then each working day |

An alert never frees capacity, closes a job or starts another attempt. When the Formen
settle a job, their three layers decide together. The Foundry owner decides when they
disagree, when one is unsure and until all three are in service. No other agent settles
a hold, and neither does one that requested the job or worked on it. For the first
workstation, the owner alone settles outcomes. Name a deputy before the first governed
lane opens.

**When a host loses contact,** work may continue only until its offline limit. The
permit fixes the limit when it is redeemed. The run deadline or the lease expiry can
end the work sooner.

| Work | Offline limit |
| --- | --- |
| Standard job | 60 minutes |
| Privileged sandbox | 15 minutes |
| Node maintenance | 0 minutes |

The clock keeps counting while a laptop sleeps. The host checks it on waking before
any new action. Review these limits once there is real data.

The achievable guarantee is **at most one open attempt and one recorded outcome per
job**. An owner may approve another attempt while an unreachable one could still be
running. A late result is refused and recorded. "Exactly once" is not promised.

### 8. Replace either part for new attempts only

```mermaid
flowchart LR
    accTitle: Changing a launcher or runtime
    accDescr: New launches are frozen. Open attempts finish under their original bindings or are held. The binding changes and a canary runs before work reopens.
    freeze["Freeze<br/>new launches"] --> list["List open<br/>attempts"]
    list --> drain["Finish, cancel<br/>or hold each one"]
    drain --> change["Change<br/>the binding"]
    change --> canary["Run one<br/>canary job"]
    canary --> open["Reopen"]
    style freeze fill:#fff0da,stroke:#a46621,color:#60370b
    style open fill:#e0f5f3,stroke:#247770,color:#104a45
```

A held attempt keeps its original launcher, runtime, node and capacity through
the change. Rollback is another change in the opposite direction. Never restore
an old database to roll back, because that would erase results and withdrawals.

Changing a launcher leaves runtimes, profiles and leases alone. Changing a
runtime leaves launchers and leases alone. Changing both at once for the same
scope is refused, so a failed canary has one possible cause. The canary is a
[test attempt](#test-attempts-come-before-evidence) and the only new launch during the freeze.

### 9. Give privileged work a disposable sandbox

Some work needs administrator rights to install tools, change configuration or
build a test environment. Give it those rights inside a **privileged sandbox**
and none on the omniNode. This is the normal home for a powerful agent.

| Execution class | Rights | Boundary | Approval |
| --- | --- | --- | --- |
| Standard | Limited to one attempt's workspace | A sandbox for one attempt, such as safeBot's, at isolation level 1 or higher | The job's approval |
| Privileged sandbox | Administrator inside the sandbox | A disposable sandbox at isolation level 2 or 3 | The job's approval, which names this class |
| Node maintenance | Administrator on the omniNode | An emptied node and a short window | A separate approval for that node and task. See decision 10. |

The approved job and worker profile fix the class before placement. A runtime
cannot raise it. A container sharing the host's kernel does not qualify by
itself for the privileged class. The sandbox has no access to the host's files,
devices, container engine socket, omniManager or management network. Level 2 has one
narrow exception, described below.

#### Match the isolation to the risk

The risk of the job decides how strongly it is separated from the machine.

| Level | Boundary | Rule |
| --- | --- | --- |
| 1 | A container | The job has no administrator rights, no client or other protected data and no open internet. It may run outside code. |
| 2 | WSL under its own Windows account | The job has administrator rights and uses only test data, approved addresses and the organization's own code or approved packages. |
| 3 | A disposable virtual machine | The job uses client or other protected data or the open internet. Or it has administrator rights and runs any other outside code. |

The owner settled these rules on December 28, 2026. Every later change needs the owner's
approval before omniGate uses it.

**Approved packages.** Building a test environment almost always needs outside packages. A
level 2 job may use those on an approved list, which names the exact version and digest of
each package and of everything it installs. The Foremen approve additions, and the owner
does so until they are in service. A job that needs another package waits for that approval
or uses level 3.

Outside code in a container shares the machine's kernel. The level 1 tests therefore treat
the code inside as hostile, and it never gets client data or the open internet.

1. **Apply the rules.** omniGate compares the rules with the facts of the job: its
   rights, whose code it runs, its data, its network access and its keys.
2. **Ask the Foremen when no rule fits.** The job waits if no rule fits or a fact is
   missing. The Domain, Tenant and Subject layers of the
   [xFactory Foremen](https://github.com/opensoft/openXfactory/blob/d253f975eff0051904fdbc9b010bcc3cc2af126d/docs/architecture.md#hermes) each give a level and a reason. The highest level
   wins. If one of them is unsure or does not answer, the owner decides. The owner
   also decides until all three are in service.
3. **Fix the level.** The permit carries it. The approver may raise it. An agent,
   runtime or launcher can never lower it. A Foremen decision covers that one job and
   grants no rights. A changed job needs a new decision.
4. **Pick a node that supports it.** omniGate chooses only an omniNode with current
   evidence for that level or a higher one. If none is free the job waits. It never
   moves down a level.

When the same kind of job keeps reaching the Foremen, they can propose a new rule for
the owner to approve.

**How a node earns a level.** It passes the escape tests for that level with its exact
Windows, WSL or virtual machine, image and omniManager versions. A change to any of
them, or an expired result, removes the level until the tests pass again. omniManager runs
the tests on its node and omniGate judges the results. The owner approves the tests. A
passed result counts for 30 days if nothing changes.

**What WSL does not separate.** Linux systems in WSL 2
[share one virtual machine and kernel](https://learn.microsoft.com/windows/wsl/about).
An administrator inside WSL can open any Windows file that
[the Windows account can open](https://learn.microsoft.com/windows/wsl/enterprise).
Level 2 therefore has its own rules.

- One standard Windows account serves one sandbox at a time. It holds no other work,
  keys or credentials and cannot open another account's files.
- Mounted Windows drives and Windows programs are turned off inside WSL. An
  administrator there could turn them back on, so the account is the real limit.
- Network limits are applied outside WSL, where the sandbox cannot change them.
- The escape tests must show that one account's WSL cannot reach another's.
- The agent runs outside that account. Linux systems in one WSL 2 virtual machine
  [share a network and kernel](https://learn.microsoft.com/windows/wsl/about), so an
  administrator in one could reach the other. At level 3 the agent runs outside the
  virtual machine for the same reason.

The account can still read the files that Windows shares with every account. That is
the narrow exception. It is one reason why level 2 never gets client data, or outside code
that is not on the approved list.

#### Build and reuse a sandbox

A test environment often takes several jobs to build and use. Each job keeps its
own approval, permit and attempt. They share a **sandbox record** owned by
omniGate, which holds the owner, scope, node, recipe digest, limits, expiry,
state and snapshot digests.

1. **Build.** An agent in a privileged job may work out the recipe. After approval,
   a builder that runs no agent rebuilds the sandbox from that recipe.
2. **Verify.** A separate check compares the rebuilt sandbox with the recipe.
   omniManager then takes a snapshot and records its digest.
3. **Use.** Standard jobs run tests in fresh copies of that snapshot. A job may
   use only sandboxes in its own scope.
4. **Destroy.** At expiry, or earlier on request, omniManager stops the
   sandbox and deletes its disks. Evidence and usage records remain.

A sandbox holds its own capacity from creation until proven destruction. Jobs
using it draw on that capacity and are not charged to the node twice. Expiry
stops new jobs, stops running ones and starts cleanup. A node that cannot prove
cleanup keeps the capacity held. Snapshots contain no credentials, and the
contents of one scope never enter a snapshot used by another.

### 10. Treat node maintenance as a separate, rare job type

Routine changes to a managed node stay with its device management service, such
as Intune. **Node maintenance** covers what that service cannot do, such as
diagnosing a broken container engine or an installation that keeps failing. An
agent may do this work with administrator rights under these rules.

1. **Diagnose first.** A read-only job inspects the node and returns a proposed
   repair, with its commands or allowed actions, expected result and recovery
   plan.
2. **Review and approve that repair.** The Foremen review the proposal first. The
   named owner of that group of nodes then approves its digest for one node and one
   window of at most two hours. A Foreman's objection goes to the owner, who records a
   reason for approving over it. No repair is approved until the Foremen are in service.
   Until then a broken node is rebuilt, or fixed by hand outside the Foundry. The
   Foremen, the job that wrote the proposal and its agent cannot approve it. For a device that an operations factory administers, that
   factory's named owner approves, within the same limit. Work outside the approved
   actions needs a new approval.
3. **Empty the node.** omniGate stops placement there and waits until no attempt
   is open. omniManager removes or seals other work's data, sandboxes and
   credentials.
4. **Confirm recovery.** Record a tested restore point or a confirmed way to
   rebuild the node.
5. **Repair.** omniManager redeems the permit and grants temporary rights.
   It sends activity records off the node as they happen. The rights end with
   the job or the window, whichever comes first. An administrator on the node
   could read a model key held there, so the key broker runs off the node. The repair
   also uses its own key, with a low limit, and that key is revoked when the job ends.
6. **Verify before reuse.** A check that runs off the node, and that the repair
   agent does not control, confirms the node's configuration, enrollment, security
   tools and omniManager. Placement resumes only if it passes. Otherwise rebuild the node.

Diagnosis and repair work on the node itself, so they have no isolation level. The
emptied node, approved actions, short window, off-node records and independent check
take its place.

omniManager, enrollment identity, security tools and device management are
outside every repair's allowed actions. An administrator can defeat local
controls, so this rule alone is not a safeguard. The protection comes from the
emptied node, short window, off-node records and independent verification. If
the records stop, the window closes and the node stays out of service.

A repair needed more than once becomes a managed package or an omniManager
change. Maintenance is limited to nodes the organization owns and manages. It
never runs on a personal or community device. On a governed host each
maintenance operation also needs its own entry in the clearing register. This
change adds none.

## Dependencies on other decisions

This draft changes none of these. Each belongs to its own owner and record.

| Decision or contract | What this design needs |
| --- | --- |
| [Component layout](../split-factory-components/design.md) | Settle which of these rules belong in openXfoundry's own specification. The layout asks for that before a runtime is selected or a live owner moves. |
| [Naming, PR #1392](https://github.com/opensoft/openXfactory/pull/1392) | Add omniManager, and omniWorker for one persistent worker. The [current record](../../../docs/omniworker-naming.md) keeps omniWorker for the worker-host product. Check the landing revision against the proposed division of work. agentTower routes sessions, omniGate selects qualified omniWorkers, omniManager controls local starts and Omnigent coordinates agents within an attempt. The [diagram at f4a2fef](https://github.com/opensoft/openXfactory/blob/f4a2fefc4f34e4b2e3286b989039d1d9e7c2b60c/docs/product-naming-and-terminology.md#the-foundry) gives worker selection to Omnigent. |
| [Collaboration, PR #1390](https://github.com/opensoft/openXfactory/pull/1390) | Keep session routing and conversations within openAgent under xMesh. Preserve independent checks for job submission, placement and evidence. |
| [PR #1378](https://github.com/opensoft/openXfactory/pull/1378) | Agree on one meaning. It names Omnigate as the whole execution layer. Here omniGate is the Foundry's entry point. |
| Connect design | Move participation, capacity and reservations from the Omnigent control plane to omniGate |
| [Enrollment successor, PR #1389](https://github.com/opensoft/openXfactory/pull/1389) | One lease per installation with a set of host-local workers. Retain the factory worker mapping separately. |
| [Clearing boundary](../add-clearing-dispatch-boundary/proposal.md) | Write an admission record before any host job starts. Pass checked results to omniGate. Keep inputs unreadable until redemption before sensitive work uses this route. Confirm how a request submitted by omniGate satisfies the origin fields. Amend the boundary before host pull serves a governed host. Allow input during a job before an agent looks up records on one. Register each maintenance operation before it runs on one. |
| [Rings rules](../add-omnigate-rings/proposal.md) | A working private ring, membership, device plan and consent before stage 3. Accept a reference to omniGate's attempt record. Allow the temporary host record as the only exception to a lease, and give the candidate Rings records a way to show one. A [separate draft](../add-temporary-host-record/proposal.md) carries this. A governed host also needs a ring binding from the enrollment successor, because existing leases carry no ring rights. |
| [xFactory Foremen](https://github.com/opensoft/openXfactory/blob/d253f975eff0051904fdbc9b010bcc3cc2af126d/docs/architecture.md#hermes) | A way for the Domain, Tenant and Subject layers to answer with an isolation level and to review a repair. Each answer is bound to the digest of the job or repair. The same layers settle a held job that only agents approved. The owner decides isolation levels and those held jobs until all three are in service. Repairs wait for them. |
| xFactory-Installer | A publisher-signed installer for a node, with separate consent to install and to run work. The first workstation waits for it. The Rings handoff lists this work as deferred. |
| [Credential access model](../../../docs/credential-access-model.md) | A credential broker in service for the factory, which issues one runtime capability grant per job that omniGate can bind and check |
| [Memory Gateway](../../specs/memory-gateway/spec.md) | Its released packet contracts, unchanged. Agree how the factory's integration identifies the attempt when an agent asks during a job. |
| [Worker credential rule](../../specs/credential-contracts/spec.md) | Allow a key broker on the host to use the key, and allow short-lived keys. The released rule requires a long-lived key in the job's environment. A [separate draft](../add-broker-held-model-credential/proposal.md) carries this. |
| [Job envelope v2](../../../contracts/hermes-runtime/hermes-job-envelope-v2.schema.yaml) | A new version, or a separate signed record, for the ring, agent, model, provider, key reference and spending cap. It has no fields for them today. Its extensions are descriptive only and may not carry them. |
| [Worker draft](../define-worker-identity-and-learning/proposal.md) | Worker IDs, qualifications and worker approvals that omniGate can read before placement and at redemption. A check-out that omniGate can request once it has chosen the node. The owner decides the two drafts together. |
| [Worker lease rule](../add-worker-enrollment-broker/specs/worker-enrollment-broker/spec.md) | Allow the [temporary host record](#the-temporary-host-record) as its only exception. A [separate draft](../add-temporary-host-record/proposal.md) carries this. Review the two together. |
| Enrollment Broker | Issue the short-lived host proof. Give omniGate a read-only lease lookup. Later, issue a lease to a host that has no GitHub runner. |
| openBot | A pinned release with a tested action gate, key broker and sandbox |
| Device management owners, such as opsXfactory | Approval of each repair to a device they administer, and agreement on which changes stay with their service. Node maintenance must not become a second way to administer it. |
| Hermes runtime | One exclusive claim per job that a service can hold. Claim and completion that can be repeated safely. Completion only by the claim holder. An approval bound to the request's digest, with a readable current state. Withdrawals and results that still work during a freeze. |

## Risks / Trade-offs

| Risk | Mitigation and cost |
| --- | --- |
| omniGate becomes a point of failure | No new starts. Bound any ongoing work by revocation, authority checks and the offline limit. Hold uncertain attempts. |
| Two contracts cost more than one | Each is smaller, and the runtime contract is local to the node. |
| A restored omniGate database has forgotten a start | Start frozen, raise the recovery number and compare records before reopening. Restarting takes longer. |
| A first test host runs without a normal lease | One named host per record, one test repository, no protected data and an end within 30 days. The owner can withdraw it. omniGate refuses the host afterward. |
| Approval lives in Hermes and attempts in omniGate, so no single transaction covers both | Recheck at redemption. A short window remains between that check and the start. |
| Host pull adds a second way to reach a machine | Limit it to hosts outside the governed estate until clearing is amended. |
| Held work ties up capacity | Show its age and owner to operators. Safe recovery takes longer than a blind retry. |
| An agent escapes a privileged sandbox | Match the isolation to the risk, keep host credentials out and test each node's boundary. WSL is weaker than a virtual machine, so it gets only test data and the organization's own code or approved packages. Virtual machines cost more memory and start time. |
| Outside code in a container attacks the kernel it shares with the machine | Test level 1 against hostile code and keep client data, administrator rights and the open internet out of it. The owner accepted the remaining risk. |
| An approved package turns out to be harmful | The list fixes its version and digest. The job has only test data and approved addresses. Taking the package off the list stops new jobs from using it at level 2. |
| The rules miss a new kind of risk | The job waits for the Foremen, and the highest level wins. This costs time and model calls. |
| No node supports the level a job needs | The job waits and shows why. It never runs at a lower level. |
| Full Rings rules and the signed installer delay the first workstation | The owner accepted this, so that job records and setup stay the same when others join. |
| The Formen let uncertain work run again | All three layers must agree, another attempt needs a fresh approval, and no attempt changes an outside service. |
| A lookup during a job exposes a record | Approve the scope first, check every request at the gate and the gateway, and record each one. The route stays closed until it has been tested. |
| A sandbox lasts longer than its job and wastes capacity | Require an owner, limit and expiry. Show unproven cleanup to operators. |
| A repair agent damages or compromises a node | Empty the node first, verify it independently and rebuild on doubt. The node is out of service meanwhile. |
| Repairs make nodes drift apart | Turn repeated repairs into managed packages. |
| Dropping a product's server also drops its safety checks | Require the action gate before the worker qualifies. openBot must maintain the gate as its sources change. |
| Provider usage reports are late or missing | Set aside the most each call can cost, charge unknown calls in full and mark estimates. A provider-side limit is still needed. |
| A runtime cannot honor every overlay | Qualify it per worker class and refuse the rest. |

## Migration Plan

| Stage | Owner and deliverable | Exit evidence |
| --- | --- | --- |
| 1. Specify | openXfactory writes candidate contracts for callers, launchers, permits, work orders and runtimes with an offline conformance suite. Each stays a candidate until two real implementations use it. | Two fake launchers and two fake runtimes pass in every combination. No production access. |
| 2. Prepare | Hermes makes its claim and approval changes. openBot runs one real agent through the gate and key broker. The factory's private ring, membership, consent and device plan work for one node. xFactory-Installer delivers the signed installer. codeXfactory runs its worker record service. omniManager can run test attempts for level 1 isolation and the ring. Owners settle what stage 3 needs. | Hermes passes its fault tests. The agent fixes one test bug. The installer's signature is verified on the node. Each dependency for stage 3 is accepted. |
| 3. First workstation | omniGate and omniManager run on hosts the organization owns, outside the governed estate, using host pull. Pass the level 1 isolation tests and the ring test first. Run a fixed command next, then the qualifying tests, then one direct Claude Code command. | An approved job goes from request to recorded result. A withdrawn, reused or expired permit starts nothing. |
| 4. Second runtime | Add Omnigent. Qualify each profile revision for the direct command and Omnigent, then a second model. | Observe Atlas against the same behavioral cases on each candidate. Switch and roll back runtimes without changing enrollment or launcher. |
| 5. Observe a governed lane | xFactory runs omniGate read-only beside one existing lane. | At least 14 days and 20 jobs with no unexplained difference in placement or state. |
| 6. Front that lane | omniGate starts the lane through the clearing launcher. omniManager redeems permits. Choose a lane that runs a fixed command. A deputy is named. | At least 20 jobs under permits. Callers use only the omniGate API. No unauthorized start or input release. |
| 7. Switch launchers | A second launcher serves an isolated host outside the governed estate. | Switch and roll back launchers with work in flight. |
| 8. Privileged sandbox | omniManager builds, copies and destroys sandboxes on an isolated host, one isolation level at a time. | Escape, expiry and cleanup tests pass for each level offered. The host is unchanged afterward. |
| 9. Node maintenance | The Formen are in service. One owned, non-production node completes a diagnosis and an approved repair. | The node is emptied, recorded off-node and independently verified before reuse. |
| 10. Lookups during a job | The route from the action gate to the Memory Gateway works on an isolated host with made-up records. | A lookup outside the scope, after withdrawal or past the limit returns nothing. |

Only stage 1 belongs to the proposed openXfactory implementation. A refused
dependency blocks the stages that need it. No job with external effects moves to
omniGate before the host checks permits. Stage 9 follows stage 8. Stage 10 can start
any time after stage 4.

### The first workstation

The first system runs on one workstation the organization owns. This tests omniGate,
permits and openBot without changing a governed lane. It proves nothing about
governed hosts, which stages 5 and 6 cover.

| Choice | First workstation |
| --- | --- |
| Factory | codeXfactory. Its private ring, Domain Foreman and credential broker apply. |
| Work | One job at a time on a test repository. No protected data. |
| omniGate | A separate service, not on the workstation that runs the jobs |
| Agent | A fixed command first. Then one direct Claude Code command with one model, using an API key held in the key broker. Omnigent follows in stage 4. |
| Setup | The publisher's signed installer. The first job waits for it. |
| Isolation | Level 1, a container. No administrator rights. Its isolation tests pass first. |
| Ring | codeXfactory's private ring, with the owner as its steward and only member, and an approved device plan |
| Worker | One worker with one skill, one active copy and one job at a time. The [worker draft](../define-worker-identity-and-learning/design.md#the-first-workstation) sets its evidence, persona, learning and tests. |
| Lease | A [temporary host record](#the-temporary-host-record) approved by the owner |
| Reviews | Atlas is the only worker, so the Domain Foreman reviews routine work. The owner does it until that Foreman is in service. |
| Worker record | A small service that codeXfactory runs, with its own database. The first job waits for it. |
| Held jobs | The owner alone decides |

### The temporary host record

The released enrollment rules give a host its authority through a lease. That lease
also registers a standing GitHub runner, which these first test hosts do not need.
Until the Enrollment Broker can lease such a host, a temporary host record takes the
lease's place. It is the only exception, and the
[temporary host record draft](../add-temporary-host-record/proposal.md) adds it to the
enrollment rules and the Rings rules.

| Question | Answer |
| --- | --- |
| Which hosts may use one? | The first workstation, and a host in the managed fleet that the owner names for its own first tests. Each needs its own record. |
| Who approves it? | The owner, by hand. omniGate reads the record and never creates, changes or extends it. |
| What does it allow? | [Test attempts](#test-attempts-come-before-evidence), and one automated job at a time on one test repository, for the factory instance's private ring, with no protected data |
| Which worker may it run? | One, which the record names with its local ID. The record also stands in for the broker's link between that worker and the host. |
| How does the host prove who it is? | It signs each redemption with its own key. That key works only with omniGate and is removed when the record ends. |
| How does it end? | On its end date, within 30 days, or as soon as the owner withdraws it |
| Can it be repeated? | Only with a new approval, and only while the broker still cannot lease the host for its ring |

The record replaces the lease, with its link between worker and host, and nothing else.
Permits, offline limits and worker approvals apply unchanged. So do all the other Rings
checks, such as membership and the owner's limits. A governed host also has to satisfy
the clearing boundary, so a record alone cannot start work there.

### Acceptance tests

Use synthetic identities and a fixed clock. Count starts and input releases with
an observer that neither launchers nor runtimes control. Tests of worker identity,
learning and qualification are in the
[worker draft](../define-worker-identity-and-learning/design.md#acceptance-tests).

| Test | Required evidence |
| --- | --- |
| Communication and execution | An acknowledged or replayed message creates zero attempts. An authorized job can proceed without an interactive session. On a shared host, room access never grants access to job evidence. |
| Every launcher with every runtime | The same client, request and output checks pass for all four combinations. One start per accepted job. |
| Launcher switch with work in flight | Open attempts finish under the old launcher. New ones use the new launcher. Runtime, profile and lease records are unchanged. |
| Runtime switch with work in flight | Open attempts keep their runtime digest. Launcher and lease records are unchanged. |
| Authority withdrawn after launch, before redemption | Zero inputs released and zero starts |
| One worker, three tool choices | Separate qualified Claude Code, Codex and fixed-command attempts leave one history. An expired qualification prevents placement. |
| Instance accounting | Two instances share one authorized attempt, one reservation and one spending limit. A third unapproved configuration cannot start. A fixed command records no instances. |
| Two local workers called W1 | Lookups use the full binding. An ambiguous mapping, stale generation or unfinished move produces no start. |
| Credential change or revoked authority | No new worker ID, no key disclosure, no action beyond the authorized attempt. |
| Permit replayed, expired or presented by another host | Refused every time, with a record |
| The answer to a redemption is lost | The same host gets the same answer. One start at most. |
| omniGate restored to a time before a redemption | It starts frozen. The old permit is refused. Zero second starts. |
| Host rebuilt without its journal | Zero starts until the host has been checked |
| An allowed action or fixed command changes after approval | Zero starts |
| Temporary host record has expired | Refused. The host receives no work. |
| Temporary host record withdrawn during a job | No further input. The job stops at the next contact or at its offline limit, whichever is first. |
| Temporary host record used with another host, key, worker, repository, ring or omniManager version | Refused every time, with a record |
| Another automated job is running on the host | The permit is not redeemed. Zero inputs released. |
| Laptop sleeps past its offline limit | Work stops on waking before any new action |
| A session and a worker share a device | Neither can read the other's files or credentials |
| Launcher delivers the same request twice | One start |
| Launcher dies before answering | No blind resend. The permit expiry or the host journal settles it. |
| Launcher contacts a node without a permit | Zero starts |
| Node cut off after redemption | Work stops at the offline limit. The job and capacity stay held. No second attempt starts. The late result is handled once. |
| Nobody answers a held job | The alert repeats. The job neither closes nor runs again by itself. |
| Only agents approved a held job | The three Foremen layers decide. A disagreement goes to the Foundry owner. The agent that did the work has no say. |
| A governed host reports straight to omniGate | Refused. Only the result checked by clearing counts. |
| Two jobs race for the last capacity | One reservation succeeds. Recorded use stays within both limits. |
| Cancellation races completion | One final outcome. Capacity is released once, after proof. |
| Runtime tries to reach a service or another node | Refused by the host and recorded |
| Runtime cannot honor a required overlay | Refused before placement |
| Action executor runs without its product's server | The job finishes without contacting that server or its vendor. |
| Agent bypasses the action gate, a hook fails, or the gate cannot record | No action runs |
| An agent asks for a tool that runs at the model provider | Refused before the call unless the work order allows it |
| An agent uses its own built-in command tool | The call passes through the action gate or does not run |
| A job names an unapproved agent, model or provider | Refused before placement |
| A planted test key is used | It appears in no input, log, result or snapshot |
| A host loses contact during agent work | Model calls stop when the grant or the offline limit ends, whichever is first. |
| A profile needs a key that is not a model key | Refused before placement |
| The next call could pass the spending cap | The broker refuses it and the attempt reports why |
| A second attempt follows one that spent money | It receives only what is left of the job's cap |
| Runtime changes | Earlier cost records remain and new ones use the same fields |
| Runtime asks for a higher execution class | Refused. The attempt keeps its approved class. |
| A job names no ring, two rings or a ring that the node has not selected | Refused before placement. It never moves to another ring. |
| A test attempt runs an untested configuration, node or launcher | Only the evidence it is meant to produce is skipped. Its output never counts as work. A test attempt with real inputs is refused. |
| The factory refuses a check-out or does not answer | No permit and no input, even if a saved copy says the worker is free. The reservation is released once. |
| Outside code without administrator rights | Level 1 with test data and approved addresses. Level 3 once client data or the open internet is added. |
| An administrator job uses approved packages | Level 2. A package that is not on the list, or has another version or digest, raises the job to level 3. |
| An escape test passed more than 30 days ago | No new job at that level until the tests pass again |
| A rule fits the job | The permit carries that level. A node without current evidence for it gets nothing, and the job waits. |
| No rule fits, or a fact is missing | The job waits. Three Foremen answers produce the highest level. With one missing or unsure, nothing starts until the owner decides. |
| An agent, runtime or launcher asks for a lower isolation level | Refused, with a record |
| A node's isolation evidence expires, or its WSL or image version changes | No new job at that level until the tests pass again |
| An administrator inside a WSL sandbox tries other accounts' files, omniManager or another sandbox | Blocked and recorded. Only files that Windows shares with every account can be read. |
| An agent looks up a record outside the scope, past the limit or after consent is withdrawn | No record is returned. The refusal is recorded without its content. |
| A profile needs lookups before that route has been tested | Refused before placement |
| A program started by the job tries the gate, key broker, host or an unlisted address | Every connection fails |
| A program started by the job tries to control the action executor | Refused. The executor still accepts actions only from the gate. If openBot cannot confirm this first, no action runs. |
| The agent runtime looks for files, folders or other connections | It finds only its gate and key broker connections |
| A command contains private text | The text appears only in logs limited to readers of that job's evidence |
| Privileged agent tries to reach the host | Blocked and recorded. Host files, settings and accounts are unchanged. |
| Tests reuse a sandbox | The snapshot came from an agent-free rebuild of the approved recipe. Each test starts from the verified snapshot digest. Changes made by one are absent from the next. |
| Sandbox expires with a job running | The job stops, cleanup runs and capacity returns once, after proof. |
| Maintenance requested on a busy or personal node | Zero administrator grants |
| Repair differs from its approved digest | Refused before any administrator grant |
| Repair was not reviewed by the Foremen, they are not in service, or its window is longer than two hours | Refused before any administrator grant |
| Activity records stop during a repair | The window closes and the node stays out of service |
| Verification fails after a repair | No placement until the node is rebuilt or passes |
| Caller without access asks about a job | A refusal that does not reveal whether the job exists |

## Settled Questions

The owner settled these on December 26, 2026 (Pacific time).

| Question | Answer |
| --- | --- |
| What is built first? | One owned workstation. Governed lanes follow. |
| Where does omniGate live? | In its own service, database and private repository, named `omniGate`. The owner holds it until someone else is named. |
| May the first workstation run without a normal lease? | Yes, under one temporary host record that ends within 30 days |
| How does the first agent sign in? | With an API key held in openBot's key broker |
| Do the agent runtime and action executor share an environment? | No. Each gets its own. |
| Who may settle a held job? | The owner alone at first. A deputy is named before the first governed lane. See the later answer below for jobs that only agents approved. |
| Do outside IDs and wallet checks belong in this draft? | No. Wallet checks have their own draft, which waits for openAgent's ID proposal. Outside IDs belong to openAgent. |
| How long may work continue without contact? | 60 minutes for standard work, 15 for a privileged sandbox and 0 for node maintenance |

The owner settled these on December 27, 2026 (Pacific time).

| Question | Answer |
| --- | --- |
| Do the worker rules belong in this draft? | No. They have [their own](../define-worker-identity-and-learning/proposal.md), which also lists the worker questions settled that day. |
| May a host in the managed fleet use a temporary host record for its own first tests? | Yes, for one test repository with no private data, for up to 30 days. It needs a full lease before any real repository. |

The owner settled these on December 28, 2026 (Pacific time).

| Question | Answer |
| --- | --- |
| Do the organization's own jobs belong to a ring? | Yes. The full Rings rules apply to every node and job from the first one. |
| What separates a privileged sandbox from the machine? | It depends on the risk of the job. The levels are a container, WSL under its own account and a virtual machine. |
| Who decides the level? | Fixed rules in omniGate. When no rule fits, the Domain, Tenant and Subject Foremen each answer and the highest level wins. |
| Which node runs the job? | Only one that supports that level |
| Who approves node maintenance, and for how long? | The Foremen review the repair, then the named owner approves it for at most two hours. |
| Which agent runs first? | A fixed command, then one direct Claude Code command, then Omnigent |
| May an agent look up protected records while it works? | Yes, through the Memory Gateway, once that route has been designed, built and tested |

The owner settled these later the same day, after a review of the drafts.

| Question | Answer |
| --- | --- |
| What may run in a container? | Any job without administrator rights, client data or open internet, even with outside code |
| Which factory does the first workstation belong to? | codeXfactory |
| Does it wait for the signed installer? | Yes |
| Who settles a held job that only agents approved? | The Formen |
| May a repair go ahead before the Formen are in service? | No. It waits. |
| What may run in WSL? | Administrator jobs with test data, approved addresses and the organization's own code or approved packages |
| What always needs a virtual machine? | Client data, the open internet, and administrator jobs with any other outside code |
| How long does a passed escape test count? | 30 days, or until something on the node changes |

One question is open. Which of these rules move to openXfoundry's own specification?
Settle it before a runtime is selected. The escape tests also have to be written and
approved before the first workstation runs a job.