---
Status: draft
Authored: 2026-12-26
Kind: governance
code_surface: openxFactory
target_release: implemented (neutral contracts and offline conformance after ratification)
---

# Let the Foundry replace its launcher and its agent runtime separately

## Why

A factory should be able to change how it runs work without changing its
clients, enrolling machines again or losing the history of a job. Today the
worker lease, current health, job assignment and approval live in different
systems, and no shared contract says which part may be replaced.

"The orchestrator" hides two different jobs. A **launcher** gets work onto a
machine, as the clearing workflow does today. An **agent runtime** does the work
once a machine has started it, as Omnigent does. One cannot stand in for the
other, so one replaceable slot for both would not make either replaceable.

## What Changes

- Give xMesh clients a stable, versioned **omniGate** API into
  [the Foundry under xMuscle](https://github.com/opensoft/openXfactory/blob/f4a2fefc4f34e4b2e3286b989039d1d9e7c2b60c/docs/product-naming-and-terminology.md#the-foundry).
  A client can request work, follow it, ask for cancellation and retrieve
  evidence without naming a machine, launcher or runtime.
- Put **openAgent** under **xMesh** for communication. **agentTower** finds
  sessions and routes notifications. **agentRooms** manages conversation
  access and history. A participant can discuss a job without gaining the
  right to submit it or see its results. See [the two paths](design.md#communication-and-execution).
- Keep admission, the choice of machine, capacity and the record of every attempt in
  omniGate, which has [its own
  repositories](https://github.com/opensoft/openXfactory/pull/1414). Existing
  authorities keep control of approval, enrollment, clearing and enforcement.
- Take the rules for **omniWorkers**, the persistent digital workers, from the
  [worker draft](../define-worker-identity-and-learning/proposal.md). It covers
  identity, skills, persona, memory, learning, tests and review. omniGate refuses
  a worker or an agent configuration without current evidence.
- Keep wallet checks in their own draft, which waits for openAgent's ID proposal.
  The ID that other organizations can check is designed in openAgent.
- Let the machine [choose the worker](design.md#placement-and-evidence). omniGate sends a job
  to one omniNode. The manager there picks a free worker copy and the program that does the
  work. omniGate checks that choice before it releases any input.
- List [the checks](design.md#every-agent-runs-inside-openbot) that every executor must pass
  before it may run an agent. Each Foundry's owner approves the executors that it allows. This
  one allows only openBot for now. A trial compares it with Claude Code alone, and then the
  owner decides again.
- Connect agents in [two layers](design.md#two-layers-of-adapters). omniManager reaches every
  executor through one contract, and each agent has its own tested adapter.
- Send a job for a team only to a worker with exactly that installation, team, role and
  subject.
- Call the local host manager **omniManager**. It manages the workers on
  an omniNode, checks local limits, requests lease renewal and reports evidence.
  Existing installer names and service identifiers remain unchanged.
- Define a small **launcher** contract. The clearing workflow is the first
  launcher. The second lets omniManager pull work on hosts outside the
  governed estate.
- Keep only shared rules here. How omniGate, omniManager and openBot do the work is in
  [openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2). It covers placement, worker location, the agent runtime,
  openBot, costs, sandbox records, recovery and replacing a part.
  See [where the rules live](design.md#context).
- Bind each permit to the digest of the approved work order, which the approval
  service signs. The machine then refuses any action the approval did not cover.
- Let an approved job choose an agent and model from approved lists, with a
  spending cap and rules on which providers may see its data.
- Require the machine to redeem a single-use **start permit** before it receives
  any input. Withdrawn authority then stops work at the machine, whichever
  launcher delivered it.
- Allow at most one open attempt per job. Hold uncertain work for evidence and never
  retry it blindly. Even an approved retry waits until the first run can no longer be
  going. A finished job never runs again. The person who approved a job settles what
  evidence cannot. The Foundry owner, or the owner's deputy, steps in when that person is
  gone. The Domain, Tenant and Subject Formen settle a job that only agents approved.
- Limit how long a machine may work after it loses contact.
- Start with [one owned workstation](design.md#the-first-workstation) for codeXfactory
  and a test repository. It waits for the signed installer. Governed lanes follow.
- Use [test attempts](design.md#test-attempts-come-before-evidence) to produce the evidence
  that later checks need. Their output never counts as work.
- Apply the [Rings rules](design.md#rings-apply-from-the-first-job) from the first job.
  Every attempt names one ring, even when one owner has all the machines.
- [Match the isolation to the risk](design.md#match-the-isolation-to-the-risk) of each
  job: a container, WSL under its own account or a virtual machine. Fixed rules in
  omniGate choose the level. A job with client data or the open internet always gets a
  virtual machine. With client data its agent gets one too. The Domain, Tenant and
  Subject Formen decide when no rule fits. The job runs only on a node that supports its
  level.
- Add a **privileged sandbox** where an agent can have administrator rights without
  having them on the machine. Several jobs can build, verify, reuse and destroy it.
- Let an agent [look up protected records](design.md#look-up-protected-records-during-a-job)
  during a job through the Memory Gateway, within an approved scope. The route stays
  closed until it has been built and tested.
- Add **node maintenance** as a separate, rare job type for repairs that device
  management cannot make. The Domain, Tenant and Subject Formen review each repair and
  the named owner approves it for at most two hours. No repair runs before they are in
  service. It needs an emptied node, off-node records and an independent check before
  the node returns to work.

## Capabilities

### New Capabilities

- [`foundry-orchestration`](specs/foundry-orchestration/spec.md) defines the separation of
  communication and execution, the caller API, rings, test attempts, permits, the choice of
  worker, the checks for executors, offline limits, the launcher contract, agent and model
  choice, isolation levels, privileged sandboxes, record lookups, the approval of node repairs,
  held jobs and who signs off a result.

### Modified Capabilities

None in this draft. Four rules must change first, and two other drafts carry the changes.

- The [worker credential rule](../../specs/credential-contracts/spec.md) puts a model
  key in the job's environment, and openBot keeps it away from the agent. The
  [model key draft](../add-broker-held-model-credential/proposal.md) changes it. openBot
  cannot be used before then.
- The [worker lease rule](../add-worker-enrollment-broker/specs/worker-enrollment-broker/spec.md)
  stops a worker that has no lease, and the first workstation has none. The
  [temporary host record draft](../add-temporary-host-record/proposal.md) changes it. No
  job can run on that workstation before then.
- The ratified [Rings boundary rule](../add-omnigate-rings/specs/omnigate-rings/spec.md)
  also requires a lease. The same
  [temporary host record draft](../add-temporary-host-record/proposal.md) changes it.
- The ratified rule on [how a machine proves itself to
  omniGate](../give-omnigate-its-own-triad/specs/factory-component-assembly/spec.md) asks for a
  proof from the enrollment service. The same draft changes it.

This adds an opt-in profile over the existing
[neutral job envelope](../../specs/neutral-job-envelope/spec.md),
[workflow gates](../../specs/workflow-gate-contract/spec.md),
[Memory Gateway](../../specs/memory-gateway/spec.md),
[Omnigent domain overlay](../../specs/omnigent-domain-overlay/spec.md),
[enrollment contract](../../../contracts/worker-enrollment/README.md) and
[clearing contract](../../../contracts/clearing/README.md). omniGate keeps its own
attempt and capacity records. Every attempt names its
[Omnigate Ring](../add-omnigate-rings/proposal.md). Existing
consumers keep their current pins and operation limits.

## Impact

The first openXfactory deliverable would be versioned contracts, synthetic
examples and an offline conformance suite. The [design](design.md) assigns later
work to the repositories that own each part and gives a migration order. See the
[review and delivery tasks](tasks.md).

The design depends on separate decisions.

- [openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2) carries these rules out. The owner reviews the two
  together, before either is ratified.
- The [worker draft](../define-worker-identity-and-learning/proposal.md) supplies
  the worker IDs, qualifications and approvals that omniGate checks.
- [omniGate's own repositories](https://github.com/opensoft/openXfactory/pull/1414) decide where
  omniGate is built. The owner ratified that change on December 29, 2026.
- omniGate holds ring participation, capacity and reservations. The ratified Connect
  design placed them in the Omnigent control plane, and the owner agreed to the move on
  December 29, 2026.
- Several workers on one node, or several copies of one worker, need the
  [enrollment successor](https://github.com/opensoft/openXfactory/pull/1389).
  Its local worker IDs need an explicit mapping to factory worker IDs.

The [dependency table](design.md#dependencies-on-other-decisions) lists the rest.

This draft authorizes no rollout and grants no administrator rights on any node.
It leaves worker groups, device enrollment, current QA restrictions, the clearing
register, released schemas and service permissions unchanged. Choosing a
second launcher or runtime for production, or retiring a current path,
requires separate evidence and an owner decision.
