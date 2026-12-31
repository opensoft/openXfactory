## Context

[The proposal](proposal.md) asks how a factory can change the way it runs work
without changing its clients, enrolling machines again or losing job history.

An earlier version of this draft put one replaceable "orchestration provider"
behind omniGate. That slot covered two different jobs. Getting an attempt onto
a machine is one. Running the agents that do the work is the other. This version
gives each its own contract and keeps the decisions between them in omniGate.

The [naming baseline in PR #1392](https://github.com/opensoft/openXfactory/blob/f4a2fefc4f34e4b2e3286b989039d1d9e7c2b60c/docs/product-naming-and-terminology.md#the-foundry)
places the Foundry inside xMuscle. This design calls the local host manager
**omniManager** and uses **omniWorker** for the persistent digital worker. The owner chose
both on December 29, 2026, and a follow-up change adds them to that baseline. Older
installer and service names stay intact. This draft deploys no service.

**Where the rules and the code live.** The
[ratified component layout](../split-factory-components/design.md) keeps shared rules and
releases in openXfactory. openXfoundry holds the tested Foundry combination, and only
xMuscle selects it. It already replays the Rings attempt examples offline. omniGate is
built in [its own repositories](https://github.com/opensoft/openXfactory/pull/1414), which
only openXfoundry selects. The owner ratified that on December 29, 2026.

On December 28, 2026 the owner split this draft the same way, before either half is
ratified. A rule stays here when something outside the Foundry must follow it or rely on
it. The rules for how omniGate, omniManager and openBot do the work are in
[openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2), named `define-foundry-operations`.
Once both drafts are ratified, a separate change may move the rules that only omniGate
follows to its own specification.

| Topic | Here | In openXfoundry's draft |
| --- | --- | --- |
| Using the Foundry | The omniGate API, chat kept apart from job approval, one ring per job, clearing | |
| Starting work | The start permit, who chooses the worker and what is checked, offline limits, temporary host record, launcher contract, test attempts | How a choice is offered, refused or handed back, reserving capacity, tracking where a worker copy is |
| Agents | Which agent, model and key a job may use, its spending cap, record lookups, what an executor must prove | openBot, the agent adapters, the agent runtime, agent runs, the spending balance, cost records, new kinds of work |
| Isolation levels and sandboxes | The levels, the job classes, who decides, who approves packages and tests | Escape tests, WSL accounts, sandbox records and snapshots |
| Node repair | Who reviews and approves, the two-hour limit | Emptying the node, off-node records, the check afterward |
| Uncertain work and results | One open attempt per job, who settles a held one, three separate result records | Receipts, attempt numbers, stop requests, late results, recovery |
| Changing a part | | Replacing a launcher or a runtime, and going back |

**Names used here.** The **Foundry owner** is the person accountable for this Foundry and
its rules. The **Foundry operator** is the person the owner names to run it from day to day.
Until then the owner does it. A **node owner** owns a machine and chooses the rings it
serves. Where this design says "the owner" without a machine, it means the Foundry owner.
**Hermes** is the approval service in use today. The rules say "approval service", so that
another product can take its place. An **xMan** is one agent on a team of xMind, and two or
more are **xMen**. A **Forman** is the xMan that leads a team, and two or more are **Formen**.
A factory can have many. This design calls on three of them, the Domain, Tenant and Subject
Formen, which Hermes runs today. Older documents call them the xFactory Foremen.

A **worker copy** is one installed copy of an omniWorker on one node, with the worker's ID and
its own copy number. An **executor** is the program on a node that runs the work. For agent
work this Foundry allows only openBot, and
[the agent runs inside it](#every-agent-runs-inside-openbot). An **agent adapter** connects one
agent, such as Claude Code, to an executor.

### What the sources establish

The pilot is in a private repository, so this table describes it without a link.

| Question | Evidence | Consequence |
| --- | --- | --- |
| What puts a job on a governed machine? | The [single-door requirement](../add-clearing-dispatch-boundary/specs/clearing-dispatch-boundary/spec.md) lets one clearing repository originate execution, converging on one workflow path per runner group. | The clearing workflow is the first **launcher**. No other launcher may reach a governed host until that contract is amended. |
| What does Omnigent run? | The pilot starts Omnigent with an agent file, inside a container that something else started. | Omnigent is an **agent runtime**. The inspected revision shows no Omnigent scheduler or server. |
| Is there scheduling logic to wrap? | The pilot has only a simple matching step for testing. | Treat it as a pilot fixture. omniGate defines placement. |
| Who else needs a launcher? | The [enrollment successor in PR #1389](https://github.com/opensoft/openXfactory/pull/1389) enrolls no general runner on personal or managed Connect devices. | Those devices need a launcher that does not depend on a runner service. |
| Where may a worker run? | The released [lease](../../../contracts/worker-enrollment/worker-lease.schema.yaml) names one worker and one runner on a host. PR #1389 proposes one lease for each host installation with a set of workers. | Several workers on one node depend on that successor. |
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
node, and running one attempt across several nodes. Combining what several copies of one
worker learned is also outside this change. Each needs its own decision.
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
    accDescr: omniGate checks authority, chooses a node and asks a launcher to deliver one attempt there. The node's omniManager chooses an omniWorker and an executor. omniGate checks that choice before omniManager redeems the permit and starts openBot. The runtime is replaceable. Results return through omniManager.
    hermes["Hermes<br/>Job authority"]
    mesh["xMesh<br/>Job client"]
    broker["Enrollment<br/>Broker"]
    record["Factory record<br/>Qualifications"]
    gate["omniGate<br/>Choose node, check worker"]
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
    host <-->|Choice, permit, results| gate
    host -->|Chooses| atlas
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
| omniGate | Admission, the choice of node, the check of the chosen worker, capacity, attempts, permits and event history | Approve work, issue leases or take a final external action | No |
| Launcher | Delivering a launch request for one attempt to its chosen node | Choose the node, hand over inputs early, retry alone or hold the only record | Yes |
| Clearing | The required check for every governed host | Be skipped or replaced as if it were only a launcher | No. A governed host needs it whichever launcher delivers the work. |
| omniWorker | Assigned work, a persistent factory identity, skills and attributable history | Qualify itself or inherit rights from a tool | Each attempt names one worker. |
| omniManager | The choice of worker copy, executor and agent for a job sent to its node, local worker health, renewal requests, permit redemption, isolation, safety limits for every executor, journal and results | Approve its own choice, issue a lease or start work on a launcher's word alone | The host enforces the contract for all its workers. |
| openBot | Action checks, key use, the agent adapters and the sandbox for one attempt | Approve work, raise its own rights or take work from anyone but omniManager | Yes, by an executor that passes [the same checks](#every-agent-runs-inside-openbot) and a new qualification of the worker profile. Each profile pins one release. |
| Agent runtime | Coordination of agent instances within one attempt | Reach Hermes, the broker, omniGate or a launcher | Yes |
| Harness | The model loop, context assembly and requests for permitted actions | Choose its own authority, approve an action or change the pinned model | Yes, with a [tested adapter](#two-layers-of-adapters) and after qualification |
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

A factory may give one worker several copies, on one node or on several. All of them are the
same worker, with one ID and one set of approvals. Each has its own copy number and does one
job at a time.

The [worker draft](../define-worker-identity-and-learning/design.md) holds those
rules. It also defines the
[five terms](../define-worker-identity-and-learning/design.md#five-definitions-for-atlas)
used in both drafts. They are worker identity, persona, worker profile, agent configuration
and agent instance. Both drafts use Atlas W-127 as the example.

#### Placement and evidence

omniGate picks the node, reserves its capacity and records every attempt. If a replaceable
part did this, changing that part would mean migrating capacity and history. The job goes to
that one node, so its omniManager holds the only copy of the job. That omniManager then
picks the worker, the executor and the agent, because it knows what is free on its own
machine. omniManager reports which worker copies it has. omniGate uses the report to skip a
node with none that fits, and never as permission.

| Step | Who | What happens |
| --- | --- | --- |
| 1. Place | omniGate | Chooses the node, reserves capacity and issues a permit that names no worker |
| 2. Choose | omniManager | Picks a free worker copy on its node, an executor that the job allows and, for agent work, an agent that the job allows |
| 3. Check | omniGate | Accepts or refuses the choice, and only while the attempt is open. omniManager cannot approve its own. |
| 4. Sign out | The owning factory | Signs that one worker copy out for this attempt |
| 5. Release | omniGate | Rechecks everything, counts the permit as redeemed and releases the input |

**A choice changes who does the work and never what is allowed.** The approved work order lists
the executors and agents that a job may use. omniManager applies the job's safety limits to
every one of them. These are its execution class, isolation level, allowed actions, network
addresses, spending cap and time limits. No choice can raise the execution class, lower the
isolation level or go around the action gate or the key broker.

**A job for a team finds its exact worker.** The work order names the installation, team, role
and subject, and the worker's record has to show the same ones. The installation is the
factory installation in the job envelope, and not a machine. When no such worker is free, the
job goes to another node or waits. omniGate refuses it only when it may no longer run, such as
after its approval has ended. It never goes to a similar worker, because that worker may carry
another subject's memory. A caller still cannot name a worker or a machine.

[openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2) gives the
detailed rules for placement and capacity.

#### Every agent runs inside openBot

This Foundry allows only openBot as the executor for agent work. A job that needs Claude Code,
Codex or another agent starts openBot, and openBot starts the agent. omniManager still picks the
agent, from those the job allows. A fixed command has no agent and may use a plain sandbox.

A sandbox that comes with an agent does not take openBot's place. Claude Code's own sandbox
[limits its shell commands and not its file tools](https://code.claude.com/docs/en/sandboxing).
openBot checks and records every action, keeps the model key away from the agent and stops at
the spending cap.

**The owner decides again after a trial.** Agents lose their built-in tools in openBot, which
may lower the quality of their work. The trial runs the same test jobs with Claude Code in
openBot and with Claude Code alone. It compares the quality, the time and the cost. The runs
with Claude Code alone are not Foundry jobs. They use a test repository without protected data,
and they qualify nothing.

**Another Foundry may allow another executor.** The shared rules require no particular product.
They list five checks that an executor has to pass for every agent that it runs:

| Check | How openBot does it |
| --- | --- |
| Every action is checked and recorded before it runs, and the agent cannot skip this | The action gate |
| Model keys stay away from the agent | The key broker |
| No model call can pass the spending cap | The key broker |
| The agent stays within the job's other safety limits | The sandbox, the gate and separate environments |
| The work stops when omniManager asks | The stop signal, and the host if openBot does not stop in time |

Each Foundry's owner approves its own list of executors, by version and digest. omniGate checks
every work order, choice and redemption against that list and prefers no product. Taking a
release off the list stops every new start with it, and running work too when a check has
failed. A test attempt needs a listed executor too, so the five checks are proven first, in
tests that are no Foundry jobs.

#### Two layers of adapters

| Layer | What it connects | Who builds and tests it |
| --- | --- | --- |
| Executor contract | omniManager to every executor: start, stop, limits, status and results | openXfoundry writes the contract. Each executor follows it, and openBot is the first. |
| Agent adapter | One agent to its executor | The maker of the executor. openBot's adapters are part of its releases. |

**openBot does not remove the need for adapters.** Every agent needs one, wherever it runs. What
openBot saves is building the safety checks again for each agent. The gate, the key broker and
the spending cap exist once, and each adapter connects its agent to them.

**The first adapter is for Claude Code.** One for Codex waits until a job needs it. It probably
also needs a second request format in the key broker. The Codex jobs in the Atlas examples show
how a second agent would work and do not schedule one.

An update of an agent can break its adapter. An executor therefore starts only the exact agent
versions that its evidence covers. The price is that a new version of an agent waits for tests
and a new openBot release. [openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2)
holds the rules for openBot's adapters.

#### Who owns each fact

Each fact has one owner.

| Fact | Owner | Rule |
| --- | --- | --- |
| Approval and its withdrawal | Hermes | omniGate reads the current decision before launch and again when the permit is redeemed |
| Claim on a job | Hermes | One claim per job, held by omniGate. Workers and launchers do not claim jobs. |
| Worker identity and history | Owning factory | Keep [one record](../define-worker-identity-and-learning/design.md#where-the-worker-record-lives) of the worker's version, check-out, configuration approvals, approved memory references and attempts. omniGate asks it live for every check-out. |
| Context for this attempt | Memory Gateway under the source's policy | Issue bounded context and audit its use. omniGate binds the packet to this attempt once the worker is accepted. |
| Skill procedures | Domain library maintainers | Publish reviewed releases and withdrawal records. Qualification remains separate. |
| Persona, profile and qualification policy | Domain | Check revisions, accepted configurations, independent evidence, scope, expiry and withdrawal. |
| Choice of worker copy, executor and agent | omniManager proposes, omniGate accepts | Recorded with the attempt. It cannot change afterward. |
| Attempt, reservation, permit and events | omniGate | At most one open attempt per job |
| Permission to use a key | The key's owner approves. The factory's credential broker issues one grant per job. | The permit carries the grant's reference. The key itself stays in the key broker. |
| Spending balance | omniGate, from openBot's reported usage | Each permit carries only what is left. Unknown usage counts as spent. |
| Worker and host health | omniManager reports, omniGate judges | An old report blocks placement. |
| Node limits and consent | Node owner, applied by omniManager | omniGate may use less than the limit and never more. |
| Ring membership, terms and device selection | omniGate, under the [Rings rules](../add-omnigate-rings/proposal.md) | It reads them before placement and again when the permit is redeemed. |
| Isolation level of a job | omniGate, from rules the owner approves | The Domain, Tenant and Subject Formen decide when no rule fits. See [decision 8](#match-the-isolation-to-the-risk). |
| Isolation levels a node supports | omniManager reports versions, omniGate judges the test evidence | Missing or expired evidence means the node does not support that level. |
| Lease and permitted workers | Enrollment Broker | omniGate reads. It never writes or extends a lease. |
| Clearing decision and dispatch record | Clearing repository | omniGate keeps a reference and never edits the record |
| What started on the node | omniManager journal | Settles uncertainty when a launcher cannot answer |
| Verified outcome | omniGate | The right attempt, host, digests and evidence |
| Recorded outcome | Hermes | One per job, reported only by the claim holder. The job is then finished and never runs again. |
| Approved use of the result | Owning domain | A separate decision after the outcome is recorded |

#### Test attempts come before evidence

Some checks need evidence that only a run can produce. An agent setup must pass its tests
before it may work, and those tests need the real setup. A **test attempt** solves this. It
is approved for one piece of evidence. It skips only the check for that evidence and an
approval that cannot exist before it.

| A test attempt may test | What accepts the evidence |
| --- | --- |
| The skill and behavior of a configuration | The [worker draft](../define-worker-identity-and-learning/design.md#who-accepts-the-evidence) |
| A node's isolation | omniGate, with tests that the Foundry owner approved |
| A node's readiness for a ring | The Rings rules |
| A changed launcher or runtime | The change's own canary check |

An escape test cannot wait for proof of a skill, because that proof needs a node that has
already passed. The owner's approval of the exact test programs takes its place, for that
test only. The approval also names the openings that the tests make on purpose.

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

1. omniGate chooses the node, creates the attempt and reservation together and issues the
   **permit**. The short-lived, single-use permit binds the job and attempt to the node,
   lease, allowed profiles and configurations, isolation level, key grant, remaining spending
   allowance, deadlines and expiry. For a job for a team it names the installation, team, role
   and subject. It says that the worker is still open. It names the
   [mode that omniGate runs in](#dependencies-on-other-decisions), so that a real machine
   refuses a permit made for a test. It carries the current recovery number and the digest of
   the **approved work order**.
2. The launcher delivers the launch request to that node.
3. omniManager checks the lease, owner limits and journal. It chooses a free worker copy, an
   allowed executor and, for agent work, an allowed agent, and journals its intent. It asks
   the Enrollment Broker for a **host proof**. The proof lasts a few minutes and names the
   host, lease and permit. omniManager shows it to omniGate with the permit and its choice.
4. omniGate checks the choice: the binding of that worker copy, its approval and
   qualification, the executor, the agent, and the exact team and subject. It records an
   accepted choice. It then gets any memory packets for that worker and asks the owning
   factory to sign that worker copy out to the node. Without an answer it repeats the
   request. A refusal by omniGate or the factory releases nothing. When omniGate refuses,
   omniManager may offer another worker copy, and it hands the permit back unused when none
   fits. When the factory refuses, the attempt closes, because an accepted choice cannot
   change.
5. omniGate rechecks approval, any clearing admission record, ring membership,
   consent, reservation, binding, isolation level, the factory's approval of the worker,
   check-out and skill evidence. For agents,
   recheck behavioral qualification for each bound configuration. Recheck any bound memory
   packet, access decision and skill release. Reject stale, missing,
   revoked or mismatched evidence before releasing inputs. Only now does the permit count as
   redeemed. A renewal that keeps the same host and profile, and the binding of the chosen
   worker copy, leaves the permit valid. A changed binding does not.
6. omniManager journals the attempt before starting openBot for an agent
   job or the authorized fixed command. openBot refuses a work order whose digest
   differs from the permit's. It checks actual components against the
   bound configurations before starting an instance. omniManager
   checks the work order and command digests for a fixed command.
   omniManager passes openBot an opaque worker reference for this attempt
   beside the work order. The host retains the full mapping. The action gate
   enforces the intersection of job, profile, class and owner limits.
7. On a host outside the governed estate, omniManager reports directly to omniGate. On a
   governed host, the result passes clearing's hosted check first. Verify the original
   execution record against the returned evidence and recheck current authority. Preserve a
   late or refused outcome in the restricted audit history. When the attempt has closed and
   its capacity is released, omniGate reports the end to the factory, which checks that
   worker copy in.

The **approved work order** lists every allowed action and network address, with the job's
ring, agent, model, provider, key reference and spending cap. It lists the executors that the
job may use. For agent work those are only executors that the Foundry allows, here releases of
openBot. For a job for a team it also names the installation, team, role and subject. The
approval service signs it when the job is approved, and nothing in it changes afterward.

Some facts exist only later. The attempt number goes in the permit. The chosen worker, its
copy, the executor, the chosen agent, the check-out and the memory packets for that worker
are added to omniGate's record of the permit once the choice is accepted. A new attempt
needs a new permit. It needs a new work order only when it also needs a fresh approval.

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

How omniGate and a host recover from lost records is in [openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2).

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

### 5. Approve what a job may use

A job's approval covers the agent and model it may use, its key, its spending cap and any
records it may look up. How omniManager starts openBot, and how openBot runs the agent
runtime behind its action gate and key broker, is in [openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2).

#### Choose the agent and model for a job

A job may request an agent and a model or let the profile supply defaults.
The agent choice identifies an approved harness option. It cannot select a
worker, an executor or a running instance. Resolve the options to exact, qualified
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
- **One spending cap covers the whole job**, however many attempts it takes.
  openXfoundry's draft says how the balance is kept.
- **Subscription logins** may not work through a broker or allow unattended use.
  Each provider needs its own review before one is used. The first agent uses an
  API key held in the key broker.
- **Data.** A provider that is not approved for the job's data is refused before
  placement. There is no automatic switch to another provider.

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

Operators have their own operations, such as finding a worker or freezing new launches.
They are in [openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2).

Every unsuccessful answer has one of three classes. **Refused** means do not
retry. **Retry** means nothing happened. **Unknown** means something may have
happened, so read the status and do not submit new work.

Authenticate independently of the payload and resolve scope before looking up a
receipt. Identical retries return the original receipt. Changed content under
the same operation ID conflicts.

### 7. Hold what is uncertain

| Situation | Action |
| --- | --- |
| A check fails before the permit is issued | Close the attempt as never started and release its capacity. |
| omniGate refuses the chosen worker copy, or none fits | Release no input. omniManager offers another one or hands the permit back unused, which closes the attempt as never started. |
| The factory refuses the check-out, the job is cancelled, or a later check fails, all before the input is released | Release no input. Close the attempt as never started, release its capacity and report the end of any check-out to the factory. |
| Permit unredeemed at expiry | Close the attempt as never started. A new attempt may follow after fresh checks. |
| One of the three cases above on a governed host, where clearing may deliver files before the permit is redeemed | Keep the attempt open until host evidence or a recorded decision closes it. Another attempt then needs proof that no input arrived, or a fresh approval. |
| Launcher and node both unreachable after redemption | Hold the job and its capacity. Do not retry. |
| Hold cannot be resolved by evidence | The person who approved the job, or a named deputy, decides with a recorded reason. If neither is available any more, the Foundry owner or the owner's deputy decides. If only agents approved it, the Domain, Tenant and Subject Formen decide. The record keeps the uncertainty. Another attempt waits until the first one can no longer be running. |
| Lease or approval withdrawn during work | Release no further input, request a stop and keep the audit record |

A hold asks two separate questions.

| Hold | Question | Who settles it | Proposed alert |
| --- | --- | --- | --- |
| Capacity | Is the work still running? | omniManager, from its journal after a restart. If the host is gone, the Foundry operator takes it out of service once the offline limit has passed. | 24 hours |
| Outcome | May the job close or run again? | The person who approved it, or a deputy they have named. If neither is available any more, the Foundry owner or the owner's deputy. If only agents approved it, the Domain, Tenant and Subject Formen. | 1 hour, then each working day |

An alert never frees capacity, closes a job or starts another attempt. When the Domain,
Tenant and Subject Formen settle a job, they decide together. A Forman that requested the job
or worked on it takes no part. The Foundry owner decides when they disagree, when one is unsure,
does not answer or may not take part, and until all three are in service. No other agent settles
a hold. On the first workstation the owner approves every job, so the owner settles outcomes, or
the owner's deputy when the owner is not available.

**When the Foundry owner is not available,** the owner's deputy decides and records why. The
owner names that person. Without a deputy the job stays held. Name the approver's deputy and
the owner's deputy before the first governed lane opens.

**When a host loses contact,** work may continue only until its offline limit. omniGate
fixes the limit in the permit when it issues it. The run deadline, the lease expiry or the
end of the signed worker copy can end the work sooner.

| Work | Offline limit |
| --- | --- |
| Standard job | 60 minutes |
| Privileged sandbox | 15 minutes |
| Node maintenance | 0 minutes |

The clock keeps counting while a laptop sleeps. The host checks it on waking before
any new action. Review these limits once there is real data.

**Before a held job runs again,** the first run must be over. The approver may decide at any
time, even while the host is unreachable. Another attempt starts only when the host proves
that its work has ended, or when its time limits have run out. After lost contact that takes
at most 60 minutes for a standard job, plus a small margin. A host that still answers but
cannot prove the end makes the job wait until the run deadline. A late result is refused and
recorded. If the first worker copy is still signed out, the new attempt uses another one.

**A finished job never runs again.** Not even a fresh approval reopens it. To do the work again,
submit a new job with its own approval.

| How a run or a job ended | Is the job finished? |
| --- | --- |
| The work ended by itself, as a success or a failure | Yes, once Hermes has recorded the outcome |
| The job was cancelled | Yes, once Hermes has recorded it |
| A held job was closed by a decision | Yes |
| A time limit, lost contact or another outside cause stopped the run | No. The job may run again with a fresh approval. |

The achievable guarantee is **at most one open attempt and one recorded outcome per job**.
"Exactly once" is not promised, because a broken host could ignore its limits.

### 8. Give privileged work a disposable sandbox

Some work needs administrator rights to install tools, change configuration or
build a test environment. Give it those rights inside a **privileged sandbox**
and none on the omniNode. This is the normal home for a powerful agent.

| Execution class | Rights | Boundary | Approval |
| --- | --- | --- | --- |
| Standard | Limited to one attempt's workspace | A sandbox for one attempt, such as safeBot's, at isolation level 1 or higher | The job's approval |
| Privileged sandbox | Administrator inside the sandbox | A disposable sandbox at isolation level 2 or 3 | The job's approval, which names this class |
| Node maintenance | Administrator on the omniNode for a repair, read-only for its diagnosis | An emptied node and a short window | A separate approval for that node and task. See decision 9. |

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
| 3 | A disposable virtual machine | The job uses client or other protected data or the open internet. Or it has administrator rights and does not meet the level 2 rule. |

The owner settled these rules on December 28, 2026. Every later change needs the owner's
approval before omniGate uses it.

**Approved packages.** Building a test environment almost always needs outside packages. A
level 2 job may use those on an approved list, which names the exact version and digest of
each package and of everything it installs. The Domain, Tenant and Subject Formen approve
additions, and the owner does so until they are in service. A job that needs another package
waits for that approval or uses level 3.

Outside code in a container shares the machine's kernel. The level 1 tests therefore treat
the code inside as hostile, and it never gets client data or the open internet.

**The agent needs the same care as the data.** An agent reads what its job reads, but it
runs outside the sandbox that carries out its actions. With client or other protected data
it gets a virtual machine of its own. For any other job a tested container is enough.

1. **Apply the rules.** omniGate compares the rules with the facts of the job: its
   rights, whose code it runs, its data, its network access and its keys.
2. **Ask three Formen when no rule fits.** The job waits if no rule fits or a fact is
   missing. The Domain, Tenant and Subject
   [Formen](https://github.com/opensoft/openXfactory/blob/d253f975eff0051904fdbc9b010bcc3cc2af126d/docs/architecture.md#hermes)
   each give a level and a reason. The highest level wins. If one of them is unsure or does
   not answer, the owner decides. The owner also decides until all three are in service.
3. **Fix the level.** The permit carries it. The approver may raise it. An agent, runtime or
   launcher can never lower it. A decision by these Formen covers that one job and grants no
   rights. A changed job needs a new decision.
4. **Pick a node that supports it.** omniGate chooses only an omniNode with current
   evidence for that level or a higher one. The job then runs at a level that the node has
   passed. Level 2 never takes outside code that is not on the approved list, so such a job
   moves from level 1 straight to level 3. If no node is free the job waits. It never moves
   down a level.

When the same kind of job keeps reaching these Formen, they can propose a new rule for the
owner to approve.

**How a node earns a level.** It passes the escape tests for that level. The owner approves
the tests. A passed result counts for 30 days if nothing on the node changes, and only for
the setup that was tested. A job that needs a network waits until that setup has passed
too. At level 1 a waiting security update can end the result sooner. How the tests run, and
what WSL does not separate, is in [openXfoundry's
draft](https://github.com/opensoft/openXfoundry-spec/pull/2).

A level 2 account can still read the files that Windows shares with every account. That is
the narrow exception. It is one reason why level 2 never gets client data, or outside code
that is not on the approved list.

### 9. Treat node maintenance as a separate, rare job type

Routine changes to a managed node stay with its device management service, such
as Intune. **Node maintenance** covers what that service cannot do, such as
diagnosing a broken container engine or an installation that keeps failing. An
agent may do this work with administrator rights under these rules.

1. **Diagnose first.** The named owner of that group of nodes approves the diagnosis. The
   node is emptied. A read-only job then inspects it and returns
   a proposed repair, with its commands or allowed actions, expected result and recovery
   plan.
2. **Review and approve that repair.** The Domain, Tenant and Subject Formen review the
   proposal first. The named owner of that group of nodes then approves its digest for one
   node and one window of at most two hours. A Forman's objection goes to that named owner,
   who records a reason for approving over it. No repair is approved until all three are in
   service. Until then a broken node is rebuilt, or fixed by hand outside the Foundry. These
   Formen, the job that wrote the proposal and its agent cannot approve it. For a device
   that an operations factory administers, that factory's named owner approves, within the
   same limit. Work outside the approved actions needs a new approval.

The node is emptied before the diagnosis, recorded during the repair and checked afterward.
Those steps are in [openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2).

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
| [openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2) | The rules that carry this design out. It follows an exact revision of the rules here. The owner reviews the two together, before either is ratified and before a runtime is selected. |
| [omniGate's own repositories, PR #1414](https://github.com/opensoft/openXfactory/pull/1414) | One place for omniGate's code, which only openXfoundry selects. Three modes: standalone test, combination test and real work. Each permit names one. One set of shared stand-ins and one minimum list of omniGate tests, both kept in openXfactory. That change wants a machine's proof to come from the enrollment service. A current [temporary host record](#the-temporary-host-record) is the one exception, and its [separate draft](../add-temporary-host-record/proposal.md) adds it to that rule. |
| [Naming, PR #1392](https://github.com/opensoft/openXfactory/pull/1392) | A follow-up change, once this PR lands, with the owner's [four naming answers](#settled-questions). The [current record](../../../docs/omniworker-naming.md) keeps omniWorker for the worker-host product as well. agentTower routes sessions, omniGate chooses the omniNode, omniManager chooses the omniWorker and controls local starts, and Omnigent coordinates agents within an attempt. The [diagram at f4a2fef](https://github.com/opensoft/openXfactory/blob/f4a2fefc4f34e4b2e3286b989039d1d9e7c2b60c/docs/product-naming-and-terminology.md#the-foundry) still gives worker selection to Omnigent, so the follow-up change replaces it. |
| [Collaboration, PR #1390](https://github.com/opensoft/openXfactory/pull/1390) | Keep session routing and conversations within openAgent under xMesh. Preserve independent checks for job submission, placement and evidence. |
| [PR #1378](https://github.com/opensoft/openXfactory/pull/1378) | One meaning for the name. This pull request calls the whole execution layer Omnigate. The owner refused that on December 29, 2026. omniGate is the Foundry's entry point and not the whole execution layer. |
| [Enrollment successor, PR #1389](https://github.com/opensoft/openXfactory/pull/1389) | One lease for each host installation with a set of host-local workers, which may include several copies of one factory worker. Retain the factory worker mapping separately. |
| [Clearing boundary](../add-clearing-dispatch-boundary/proposal.md) | Write an admission record before any host job starts. Pass checked results to omniGate. Keep inputs unreadable until redemption before sensitive work uses this route. Confirm how a request submitted by omniGate satisfies the origin fields. Amend the boundary before host pull serves a governed host. Allow input during a job before an agent looks up records on one. Register each maintenance operation before it runs on one. |
| [Rings rules](../add-omnigate-rings/proposal.md) | A working private ring, membership, device plan and consent before stage 3. omniGate holds these records. Accept a reference to omniGate's attempt record. Allow the temporary host record as the only exception to a lease, and give the candidate Rings records a way to show one. A [separate draft](../add-temporary-host-record/proposal.md) carries this. A governed host also needs a ring binding from the enrollment successor, because existing leases carry no ring rights. |
| [Formen](https://github.com/opensoft/openXfactory/blob/d253f975eff0051904fdbc9b010bcc3cc2af126d/docs/architecture.md#hermes) | A way for the Domain, Tenant and Subject layers to answer with an isolation level and to review a repair. Each answer is bound to the digest of the job or repair. The same layers settle a held job that only agents approved. The owner decides isolation levels and those held jobs until all three are in service. Repairs wait for them. |
| xFactory-Installer | A publisher-signed installer for a node, with separate consent to install and to run work. The first workstation waits for it. The Rings handoff lists this work as deferred. |
| [Credential access model](../../../docs/credential-access-model.md) | A credential broker in service for the factory, which issues one runtime capability grant per job that omniGate can bind and check |
| [Memory Gateway](../../specs/memory-gateway/spec.md) | Its released packet contracts, unchanged. Agree how the factory's integration identifies the attempt when an agent asks during a job. |
| [Worker credential rule](../../specs/credential-contracts/spec.md) | Allow a key broker on the host to use the key, and allow short-lived keys. The released rule requires a long-lived key in the job's environment. A [separate draft](../add-broker-held-model-credential/proposal.md) carries this. |
| [Job envelope v2](../../../contracts/hermes-runtime/hermes-job-envelope-v2.schema.yaml) | A separate record signed by the approval service, the approved work order, for the ring, agent, model, provider, key reference, spending cap and allowed executors, and for the installation, team, role and subject of a job for a team. The released envelope stays as it is. It names an installation and always a customer subject. Both must agree with the work order wherever that names them. When the work order names no subject, the one in the envelope gives access to nothing. It has no fields for the rest, and its extensions are descriptive only and may not carry them. |
| [Worker draft](../define-worker-identity-and-learning/proposal.md) | Worker IDs, copy numbers, team and subject, qualifications and worker approvals that omniGate can read when it checks a choice and again at redemption. A check-out for one worker copy that omniGate can request once it has accepted the choice. The owner decides the two drafts together. |
| [Worker lease rule](../add-worker-enrollment-broker/specs/worker-enrollment-broker/spec.md) | Allow the [temporary host record](#the-temporary-host-record) as its only exception. A [separate draft](../add-temporary-host-record/proposal.md) carries this. Review the two together. |
| Enrollment Broker | Issue the short-lived host proof. Give omniGate a read-only lookup that shows the latest lease of a host. Later, issue a lease to a host that has no GitHub runner. |
| Device management owners, such as opsXfactory | Approval of each repair to a device they administer, and agreement on which changes stay with their service. Node maintenance must not become a second way to administer it. |
| Hermes runtime | One exclusive claim per job that a service can hold. Claim and completion that can be repeated safely. Runs and completion only by the claim holder, and no run of a finished job. An approval bound to the request's digest, with a readable current state. A signature on each approved work order. Withdrawals and results that still work during a freeze. |

On December 29, 2026 the owner decided every row. The meaning of Omnigate in PR #1378 is
refused. The Rings and job envelope rows are accepted as changed above, and all other rows
are accepted as they stand. This design does not depend on the refused one. An accepted row
keeps the need in this design. It does not say that the other part is ready. After a final
read of all the drafts that day, the owner added the omniGate row and the signature on
each work order. The [settled questions](#settled-questions) list the answers.

## Risks / Trade-offs

| Risk | Mitigation and cost |
| --- | --- |
| Two contracts cost more than one | Each is smaller, and the runtime contract is local to the node. |
| Every agent needs its own adapter, and an update of the agent can break it | Start with one agent. Only tested versions start, so updates arrive later. |
| The rules live in two repositories and could drift apart | Each rule has one home. openXfoundry follows an exact revision of the shared rules, and the shared rule wins when the two disagree. |
| A first test host runs without a normal lease | One named host per record, one test repository, no protected data and an end within 30 days. The owner can withdraw it. omniGate refuses the host afterward. |
| Approval lives in Hermes and attempts in omniGate, so no single transaction covers both | Recheck at redemption. A short window remains between that check and the start. |
| Host pull adds a second way to reach a machine | Limit it to hosts outside the governed estate until clearing is amended. |
| Held work ties up capacity | Show its age and owner to operators. Safe recovery takes longer than a blind retry. |
| An agent escapes a privileged sandbox | Match the isolation to the risk, keep host credentials out and test each node's boundary. WSL is weaker than a virtual machine, so it gets only test data and the organization's own code or approved packages. Virtual machines cost more memory and start time. |
| Outside code in a container attacks the kernel it shares with the machine | Test level 1 against hostile code and keep client data, administrator rights and the open internet out of it. The owner accepted the remaining risk. |
| The agent of a client-data job handles that data outside the sandbox | Give the agent its own virtual machine. Each such job then needs two, which costs more memory and start time. |
| An approved package turns out to be harmful | The list fixes its version and digest. The job has only test data and approved addresses. Taking the package off the list stops new jobs from using it at level 2. |
| The rules miss a new kind of risk | The job waits for the Domain, Tenant and Subject Formen, and the highest level wins. This costs time and model calls. |
| No node supports the level a job needs | The job waits and shows why. It never runs at a lower level. |
| Full Rings rules and the signed installer delay the first workstation | The owner accepted this, so that job records and setup stay the same when others join. |
| The Domain, Tenant and Subject Formen let uncertain work run again | All three layers must agree, another attempt needs a fresh approval and waits until the first can no longer be running, and no attempt changes an outside service. |
| A lookup during a job exposes a record | Approve the scope first, check every request at the gate and the gateway, and record each one. The route stays closed until it has been tested. |
| A repair agent damages or compromises a node | Empty the node first, verify it independently and rebuild on doubt. The node is out of service meanwhile. |
| A diagnosis reads the data of other jobs | Empty the node first. A node with a held job waits until someone settles that job. |
| Repairs make nodes drift apart | Turn repeated repairs into managed packages. |

## Migration Plan

| Stage | Owner and deliverable | Exit evidence |
| --- | --- | --- |
| 1. Specify | openXfactory writes candidate contracts for callers, launchers, permits and work orders with an offline conformance suite, one set of shared stand-ins and the minimum list of omniGate tests. openXfoundry writes the contracts for executors, agent adapters and the runtime, which only the Foundry uses, and the tests for its own rules. Each contract stays a candidate until two real implementations use it. | Two fake launchers and two fake runtimes pass in every combination. No production access. |
| 2. Prepare | Hermes makes its claim and approval changes. openBot runs one real agent through its adapter, the gate and the key broker. The owner puts that release on the list of allowed executors. The factory's private ring, membership, consent and device plan work for one node. xFactory-Installer delivers the signed installer. codeXfactory runs its worker record service. omniManager can run test attempts for level 1 isolation and the ring. Owners settle what stage 3 needs. | Hermes passes its fault tests. The agent fixes one test bug. The evidence covers all five checks for that agent version. The installer's signature is verified on the node. Each dependency for stage 3 is accepted. |
| 3. First workstation | omniGate and omniManager run on hosts the organization owns, outside the governed estate, using host pull. Pass the level 1 isolation tests first. Qualify one fixed command, then pass the ring test with it. Run that command as a job next. Then run the agent's qualifying tests and one direct Claude Code command inside openBot. Last, run [the trial](#every-agent-runs-inside-openbot) that compares it with Claude Code alone. | An approved job goes from request to recorded result. A withdrawn, reused or expired permit starts nothing. The owner has the results of the trial. |
| 4. Second runtime | Add Omnigent. Qualify each profile revision for the direct command and Omnigent, then a second model. | Observe Atlas against the same behavioral cases on each candidate. Switch and roll back runtimes without changing enrollment or launcher. |
| 5. Observe a governed lane | xFactory runs omniGate read-only beside one existing lane. | At least 14 days and 20 jobs with no unexplained difference in placement or state. |
| 6. Front that lane | omniGate starts the lane through the clearing launcher. omniManager redeems permits. Choose a lane that runs a fixed command. The approver's deputy and the owner's deputy are named. | At least 20 jobs under permits. Callers use only the omniGate API. No unauthorized start or input release. |
| 7. Switch launchers | A second launcher serves an isolated host outside the governed estate. | Switch and roll back launchers with work in flight. |
| 8. Privileged sandbox | omniManager builds, copies and destroys sandboxes on an isolated host, one isolation level at a time. | Escape, expiry and cleanup tests pass for each level offered. The host is unchanged afterward. |
| 9. Node maintenance | The Domain, Tenant and Subject Formen are in service. One owned, non-production node completes a diagnosis and an approved repair. | The node is emptied, recorded off-node and independently verified before reuse. |
| 10. Lookups during a job | The route from the action gate to the Memory Gateway works on an isolated host with made-up records. | A lookup outside the scope, after withdrawal or past the limit returns nothing. |

Only the shared part of stage 1 belongs to the proposed openXfactory implementation. A refused
dependency blocks the stages that need it. No job with external effects moves to
omniGate before the host checks permits. Stage 9 follows stage 8. Stage 10 can start
any time after stage 4.

### The first workstation

The first system runs on one workstation the organization owns. This tests omniGate,
permits and openBot without changing a governed lane. It proves nothing about
governed hosts, which stages 5 and 6 cover.

| Choice | First workstation |
| --- | --- |
| Factory | codeXfactory. Its private ring, Domain Forman and credential broker apply. |
| Work | One job at a time on a test repository. No protected data. |
| omniGate | A separate service, not on the workstation that runs the jobs |
| Agent | A fixed command first. Then one direct Claude Code command inside openBot with one model, using an API key held in the key broker. Omnigent follows in stage 4. |
| Setup | The publisher's signed installer. The first job waits for it. |
| Isolation | Level 1, a container. No administrator rights. Its isolation tests pass first. |
| Ring | codeXfactory's private ring, with the owner as its steward and only member, and an approved device plan |
| Worker | One worker with one skill, one copy and one job at a time. More copies are allowed and not needed here. The [worker draft](../define-worker-identity-and-learning/design.md#the-first-workstation) sets its evidence, persona, learning and tests. |
| Lease | A [temporary host record](#the-temporary-host-record) approved by the owner |
| Reviews | Atlas is the only worker, so the Domain Forman reviews routine work. The factory's owner does it until that Forman is in service. |
| Worker record | A small service that codeXfactory runs, with its own database. The first job waits for it. |
| Held jobs | The owner decides, or the owner's deputy when the owner is not available |

### The temporary host record

The released enrollment rules give a host its authority through a lease. That lease
also registers a standing GitHub runner, which these first test hosts do not need.
Until the Enrollment Broker can lease such a host, a temporary host record takes the
lease's place. It is the only exception, and the
[temporary host record draft](../add-temporary-host-record/proposal.md) adds it to the
enrollment rules, the Rings rules and omniGate's rule on how a machine proves itself.

| Question | Answer |
| --- | --- |
| Which hosts may use one? | The first workstation, and a host in the managed fleet that the owner names for its own first tests. Each needs its own record. |
| Who approves it? | The owner, by hand. omniGate stores the record. Only the owner creates, changes or withdraws it, and omniGate never extends it. |
| What does it allow? | [Test attempts](#test-attempts-come-before-evidence), and one automated job at a time on one test repository, for the factory instance's private ring, with no protected data |
| Which worker may it run? | One copy of one worker, which the record names with its local ID. The record also stands in for the broker's link between that worker and the host. |
| How does the host prove who it is? | It signs each redemption with its own key. While the record is current, omniGate accepts this in real work as the one exception to a proof from the enrollment service. The key works only with omniGate and is removed when the record ends. |
| How does it end? | On its end date, within 30 days, or as soon as the owner withdraws it |
| Can it be repeated? | Only with a new approval, and only while the broker still cannot lease the host for its ring |
| May a host use one after its lease was refused, expired or revoked? | Only if the approval names that decision and says why it no longer applies |

The record replaces the lease, with its link between worker and host, and nothing else.
Permits, offline limits and worker approvals apply unchanged. So do all the other Rings
checks, such as membership and the owner's limits. A governed host also has to satisfy
the clearing boundary, so a record alone cannot start work there.

### Acceptance tests

Use synthetic identities and a fixed clock. Count starts and input releases with
an observer that neither launchers nor runtimes control. Tests of worker identity,
learning and qualification are in the
[worker draft](../define-worker-identity-and-learning/design.md#acceptance-tests). Tests of
placement, openBot, costs, sandboxes, recovery and replacement are in
[openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2).

| Test | Required evidence |
| --- | --- |
| Communication and execution | An acknowledged or replayed message creates zero attempts. An authorized job can proceed without an interactive session. On a shared host, room access never grants access to job evidence. |
| Authority withdrawn after launch, before redemption | Zero inputs released and zero starts |
| Permit replayed, expired or presented by another host | Refused every time, with a record |
| A node has three copies of one worker and three jobs | Each job gets its own copy, choice and check-out. Three starts. |
| Two attempts choose the same worker copy | One choice is accepted. The other is refused and releases nothing. |
| The factory refuses to sign out an accepted worker copy | The attempt closes as never started. Zero inputs released. Its capacity returns once. |
| A choice arrives after the job was cancelled, while its permit is still valid | Refused. No worker copy is taken and no check-out is requested. |
| The factory withdraws the worker after the check-out and before the redemption | Zero inputs released. The attempt closes and the copy is checked in once. |
| omniManager chooses a copy that is bound to another node, an unapproved worker, or an executor or agent that the job does not allow | Refused every time, with a record. Zero inputs released. |
| The work order of an agent job lists Claude Code itself as an executor | No permit is issued. Zero starts. |
| An executor lets an agent run an action without a recorded check | The Foundry does not allow it. No permit names it for agent work. |
| A second Foundry allows another executor that passes every check | Its jobs may use it. The first Foundry still refuses it. |
| The owner takes an openBot release off the list after a job was approved with it | No new permit, accepted choice or redemption with that release. Zero inputs released. |
| omniManager reports a start without an accepted choice or a check-out | The permit was not redeemed. Zero inputs released. |
| A job for subject A finds only subject B's worker, with the same skill | Refused. The job goes to another node or waits, and nothing of subject B is opened. |
| A team job names no subject and its envelope names one | Not refused for that. Only a worker without a subject fits, and nothing of that subject is opened. |
| No worker copy on the node fits | The permit comes back unused with proof that nothing started. The capacity returns once. Another node may get the job under a new attempt. |
| A caller names a worker, a copy, an executor or a machine | Refused before placement |
| The answer to a redemption is lost | The same host gets the same answer. One start at most. |
| An allowed action or fixed command changes after approval, or the work order was never signed | Zero starts |
| Temporary host record has expired | Refused. The host receives no work. |
| Temporary host record withdrawn during a job | No further input. The job stops at the next contact or at its offline limit, whichever is first. |
| Temporary host record used with another host, key, worker, repository, ring or omniManager version | Refused every time, with a record |
| Another automated job is running on the host | The permit is not redeemed. Zero inputs released. |
| Laptop sleeps past its offline limit | Work stops on waking before any new action |
| A session and a worker share a device | Separate accounts. Neither can read the other's files or credentials. |
| An agent approves a job that it requested | Refused, with a record. Zero starts. |
| Launcher delivers the same request twice | One start |
| Launcher dies before answering | No blind resend. The permit expiry or the host journal settles it. |
| Launcher contacts a node without a permit | Zero starts |
| Node cut off after redemption | Work stops at the offline limit. The job and capacity stay held. No second attempt starts. The late result is handled once. |
| Another attempt is approved while the node is cut off | The decision is recorded. Zero starts until the node proves the end or its time limits have run out. |
| Nobody answers a held job | The alert repeats. The job neither closes nor runs again by itself. |
| The approver of a held job has left and named no deputy | The Foundry owner, or the owner's deputy, decides and records why. |
| The Foundry owner approved a held job and is not available | The owner's deputy decides and records why. Without a deputy the job stays held. |
| Someone asks for another run of a finished job, even with a fresh approval | Refused by omniGate and by the approval service. Zero permits. The same holds for a job that a decision closed. |
| A time limit stopped a run, its end is proven and a fresh approval exists | The job is not finished. One further attempt after new checks. |
| A service without the job's claim asks for a run | Refused. Zero starts. |
| Only agents approved a held job | The three Formen decide. A disagreement goes to the Foundry owner, and so does a job that one of the three requested or worked on. The agent that did the work has no say. |
| A governed host reports straight to omniGate | Refused. Only the result checked by clearing counts. |
| A job names an unapproved agent, model or provider | Refused before placement |
| A host loses contact during agent work | Model calls stop when the grant or the offline limit ends, whichever is first. |
| A profile needs a key that is not a model key | Refused before placement |
| Runtime asks for a higher execution class | Refused. The attempt keeps its approved class. |
| A job names no ring, two rings or a ring that the node has not selected | Refused before placement. It never moves to another ring. |
| A test attempt runs an untested configuration, node or launcher | Only the checks for the evidence it is meant to produce are skipped or replaced. Its output never counts as work. A test attempt with real inputs is refused. |
| Outside code without administrator rights | Level 1 with test data and approved addresses. Level 3 once client data or the open internet is added. |
| An administrator job uses approved packages | Level 2. A package that is not on the list, or has another version or digest, raises the job to level 3. |
| An escape test passed more than 30 days ago | No new job at that level until the tests pass again |
| A node with no evidence takes its first escape test | Allowed with the approved programs and openings, and refused with any others. The node gets no ordinary job before it passes. |
| A level 1 job needs a network and the node was tested without one | The job waits |
| A node has evidence only for a higher level | The job runs at that level, never in an untested container. Outside code that is not on the approved list never runs at level 2. |
| An agent works with protected data | The agent and its actions get separate virtual machines |
| A rule fits the job | The permit carries that level. A node without current evidence for it gets nothing, and the job waits. |
| No rule fits, or a fact is missing | The job waits. Three Formen answers produce the highest level. With one missing or unsure, nothing starts until the owner decides. |
| An agent, runtime or launcher asks for a lower isolation level | Refused, with a record |
| An agent looks up a record outside the scope, past the limit or after consent is withdrawn | No record is returned. The refusal is recorded without its content. |
| A profile needs lookups before that route has been tested | Refused before placement |
| Privileged agent tries to reach the host | Blocked and recorded. Host files, settings and accounts are unchanged. |
| Maintenance requested on a busy or personal node | No diagnosis or repair starts. Zero administrator grants. |
| Repair differs from its approved digest | Refused before any administrator grant |
| Repair was not reviewed by the Domain, Tenant and Subject Formen, they are not in service, or its window is longer than two hours | Refused before any administrator grant |
| Caller without access asks about a job | A refusal that does not reveal whether the job exists |
| A client asks for an unknown operation version or feature | Refused as incompatible. Nothing is reserved. |
| omniGate cannot tell whether a job reached its node | The caller gets the unknown class and the job ID. A second submission creates no attempt. |
| One owner, one private ring | The first job starts only on a node whose owner selected that ring. |
| A second node owner joins | Earlier attempts keep their ring. The new node gets only the rings its owner selected. |
| Clearing delivered files, and the permit then expires unredeemed or the factory refuses the check-out | The attempt stays open until host evidence or a recorded decision closes it. |
| A governed host holds a temporary host record and clearing refuses the job | Zero starts |
| A temporary host record is approved after a revoked lease without naming it | Refused. Zero starts. |
| A launcher with an incomplete list of attempts is retired | Refused until every open attempt has a verified end or a recorded decision |
| A job selects an approved agent and model | The attempt records and uses exactly those choices. |
| A paid job has no spending cap, or uses a login nobody has reviewed | Refused before placement |
| A governed job names an operation outside the closed register | Refused before an attempt exists, with a record |
| An approval is withdrawn during a job on a connected host | No further input, action or model call. Capacity returns only after the host proves the stop. |
| A verified result has no domain approval | It stays unused |

## Settled Questions

The owner settled these on December 26, 2026 (Pacific time).

| Question | Answer |
| --- | --- |
| What is built first? | One owned workstation. Governed lanes follow. |
| Where does omniGate live? | In its own service with its own database. The owner is accountable for it until someone else is named. |
| May the first workstation run without a normal lease? | Yes, under one temporary host record that ends within 30 days |
| How does the first agent sign in? | With an API key held in openBot's key broker |
| Do the agent runtime and action executor share an environment? | No. Each gets its own. |
| Who may settle a held job? | The owner alone at first. A deputy is named before the first governed lane. The later answers below cover jobs that only agents approved and approvers who have left. |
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
| Who decides the level? | Fixed rules in omniGate. When no rule fits, the Domain, Tenant and Subject Formen each answer and the highest level wins. |
| Which node runs the job? | Only one that supports that level |
| Who approves node maintenance, and for how long? | The Domain, Tenant and Subject Formen review the repair, then the named owner approves it for at most two hours. |
| Which agent runs first? | A fixed command, then one direct Claude Code command, then Omnigent |
| May an agent look up protected records while it works? | Yes, through the Memory Gateway, once that route has been designed, built and tested |

The owner settled these later the same day, after a review of the drafts.

| Question | Answer |
| --- | --- |
| What may run in a container? | Any job without administrator rights, client data or open internet, even with outside code |
| Which factory does the first workstation belong to? | codeXfactory |
| Does it wait for the signed installer? | Yes |
| Who settles a held job that only agents approved? | The Domain, Tenant and Subject Formen |
| May a repair go ahead before the Domain, Tenant and Subject Formen are in service? | No. It waits. |
| What may run in WSL? | Administrator jobs with test data, approved addresses and the organization's own code or approved packages |
| What always needs a virtual machine? | Client data, the open internet, and administrator jobs that do not meet the WSL rule |
| How long does a passed escape test count? | 30 days, or until something on the node changes |

The owner settled where these rules live on the same day.

| Question | Answer |
| --- | --- |
| Which rules move to openXfoundry's own specification? | Eight that only the Foundry itself carries out, including the whole rule on the agent runtime and openBot. Six more are split. For those, who decides and the safety limits stay here. |
| When do they move? | Before either draft is ratified |

The owner settled these after both drafts were reviewed together.

| Question | Answer |
| --- | --- |
| How can a new node take its first escape test? | The owner approves the exact test programs. For that test only, this takes the place of proof that the worker has the skill. |
| Where does the agent of a client-data job run? | In a virtual machine of its own |
| Is a node emptied before its diagnosis? | Yes, as before a repair |

The owner answered these on December 29, 2026 (Pacific time) for the Rings, enrollment,
clearing and approval service rules. The answers ratify no draft.

| Question | Answer |
| --- | --- |
| May a temporary host record stand in for the lease that Rings needs? | Yes, only in the private ring of the factory instance that runs the test |
| Can the Rings records show one? | They will. The Rings owner adds a way to show it. |
| Are there other exceptions to needing a lease? | No. The temporary host record is the only one. |
| What does the Enrollment Broker do with one? | It refuses it as a lease and records the refusal. |
| Does this draft change the clearing rules? | No, and it describes them correctly. |
| Who holds the claim on a Foundry job? | omniGate, a service. Each job has one claim. |
| When must Hermes meet the [needs in its row](#dependencies-on-other-decisions)? | Before the first workstation runs a job |

The owner settled these names later that day.

| Question | Answer |
| --- | --- |
| Who picks the worker for a job? | omniGate. Omnigent only divides the work inside one job. The owner changed the first part [that evening](#the-later-choice-of-worker). |
| What is the program on each omniNode called? | omniManager |
| What does omniWorker mean? | One persistent digital worker. The worker-host product keeps the name too. |
| Where are guild and crew defined? | In the shared naming reference. The worker draft keeps their rules. |

The owner settled these the same day, after a [review of every scenario](review/scenario-review.md).

| Question | Answer |
| --- | --- |
| Who approves a node's diagnosis? | The named owner of that group of nodes, who also approves the repair. The three Formen need not review it. |
| Who is the Foundry operator? | A person the Foundry owner names, and the owner until then |

The owner then confirmed how the work is divided and what each other part must provide.

| Question | Answer |
| --- | --- |
| What does omniGate answer for? | Admitting jobs, choosing the node, the claim, and the records of attempts, capacity and rings. omniManager [picks the worker](#the-later-choice-of-worker) and omniGate checks that choice. |
| What does the factory answer for? | Approving its workers, issuing key grants and deciding whether a result may be used. Its own service signs workers out and in. |
| Where do a job's ring, agent, model and spending cap go? | In the approved work order, a separate signed record. The job envelope does not change. |
| Is Omnigate a name for the whole execution layer? | No. omniGate is the Foundry's entry point. |

The owner settled these on the same day, after a final read of all the drafts together.

| Question | Answer |
| --- | --- |
| Does a temporary host record prove a machine to omniGate? | Yes, while the record is current. Any other machine needs a proof from the enrollment service. |
| Who signs the approved work order? | The approval service, when the job is approved. Facts that exist only later go in the permit. The worker and its memory packets now join it [after the choice](#the-later-choice-of-worker). |
| Who settles a held job when its approver is gone and named no deputy? | The Foundry owner |

The owner settled these on December 30, 2026 (Pacific time).

| Question | Answer |
| --- | --- |
| May a held job run again while its first machine could still be working on it? | No. The approver may decide earlier, but the job [waits](#7-hold-what-is-uncertain) until that machine proves the end or its time limits have run out. |
| May a finished job run again? | No. The work needs a new job with its own approval. |
| Does a run that a time limit stopped finish its job? | No. The job may run again with a fresh approval. A run that ended by itself finishes the job, also when it failed. So does a decision to close a held job. |
| Does omniGate's ratified rule on a machine's proof change? | Yes. The [temporary host record draft](../add-temporary-host-record/proposal.md) adds its one exception there too. |
| Who decides about a held job when the Foundry owner is not available? | A deputy that the owner names. Without one the job stays held. |

No question about these rules is open. The level 1 escape tests are written and approved in
openXfoundry's draft. Their programs must still be built and passed before the first
workstation runs a job. The tests for levels 2 and 3 still have to be written.

### The later choice of worker

The owner changed how a worker is chosen on the evening of December 29, 2026 (Pacific time).
These answers replace the earlier ones where they differ.

| Question | Answer |
| --- | --- |
| Who picks the node, and who picks the worker? | omniGate picks the node. The omniManager on that node picks the worker. |
| How many machines get a job? | One, so its omniManager has the only copy of that job |
| Who picks the program that does the work? | omniManager, from what is on that node. The answer on December 30 below says how agents run. |
| Who applies the safety limits? | omniManager, to every executor |
| May a node hold several copies of one worker? | Yes, and so may other nodes. Each copy has its own copy number. |
| What is a Forman? | The xMan that leads a team. Two or more are Formen. |

The owner settled one more point on December 30, 2026 (Pacific time).

| Question | Answer |
| --- | --- |
| May Claude Code, Codex or another agent run outside openBot? | Not for now. All agents run [inside it](#every-agent-runs-inside-openbot). The owner decides again after a trial compares it with Claude Code alone. |

The owner agreed to the detailed rules the same day, from a summary of them. The
[worker draft](../define-worker-identity-and-learning/design.md#the-later-answers-on-copies)
and [openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2) list the
answers that belong there.

| Question | Answer |
| --- | --- |
| What if the factory refuses to sign out the chosen worker copy? | That attempt closes. The job needs a new one. |
| What if no worker copy on the node fits? | The job goes to another node or waits. It returns to the same node only when something there changes or an operator allows it. |
| Who may do a job for a team? | Only a worker with exactly that installation, team, role and subject. Otherwise the job waits or is refused. |

The owner chose [two layers of adapters](#two-layers-of-adapters) later that day.

| Question | Answer |
| --- | --- |
| How do agents connect to the Foundry? | In two layers. omniManager reaches every executor through one contract. In openBot each agent has its own tested adapter, and Claude Code comes first. |
| Must every Foundry use openBot? | No. The shared rules list the checks that every executor has to pass. This Foundry allows only openBot for now. |
