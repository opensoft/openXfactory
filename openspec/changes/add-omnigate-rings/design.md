## Context

A ring answers **whose jobs may this device accept?** An organization
identifies a relationship. A runner group helps deliver a job. Neither alone
is a contributor's permission. See the [proposal](proposal.md) and the
[identity rules](../../../contracts/identity-brokering/README.md).

The [existing worker contract](../../../contracts/worker-enrollment/README.md)
admits fleet hosts and volunteer engineers. The [current request schema](../../../contracts/worker-enrollment/worker-enrollment-request.schema.yaml)
limits the subject to host or engineer and has no ring selection. The
[current intake specification](../../specs/workstation-intake/spec.md)
directs managed intake to Microsoft. This design resolves the public
eligibility question in the [personal enrollment notes](../../../ideation/brainstorm/omni-unattended-worker-enrollment-authorization.md)
while keeping that management path intact.

## Goals / Non-Goals

A contributor can use one account and installation for several explicitly
chosen sources. A private customer can keep its jobs within its own ring.
A person without an invitation can contribute to public communities. A
factory controls what it releases. A device owner controls what it receives.

This version covers Windows, invitation-based and community participation,
and verifiable limits. Scope excludes credit trading, payments, blanket
remote administration, general access to repositories, and any authorization
to process patient data. No pilot machine or existing queue is migrated by
approving this design.

## Decisions

### 1. A single journey with independent decisions

1. **Get the app.** Start at a public download page or an invitation. Verify
   the publisher and signed version. The installer has no customer-specific
   credential or approval. The same signed release can be distributed by
   Intune under the managed route.
2. **Sign up or sign in.** A personal email verification route is always
   available. An organization can also offer federated sign-in. Return from
   the browser to the pending request without auto-merging identities or
   embedding reusable secrets in links. Offer recovery, accessible retry,
   abuse controls and a way to report a suspicious invitation.
3. **Choose rings.** Show “Invitations”, “My rings” and “Browse communities”.
   Each card identifies the steward, scope, job examples, data restrictions,
   eligible devices and terms. Accept or request membership independently.
   Show pending, denied, suspended and active states. Only active memberships
   can be selected for this computer. Begin with everything off.
4. **Set limits.** Show the total offered, per-ring amounts, unused capacity
   and an hours preview in local time. A customer can impose smaller limits.
   Show two explicit decisions on the review screen, one for installation and
   one for the selected work. If a different owner must approve, show who
   needs to act and leave the request pending. A managed device also needs its
   administrator's policy approval.
5. **Prepare and test.** Inspect only authorized facts. Check hardware, disk,
   virtualization when needed and enforceable isolation before requesting
   local elevation. Use a dedicated worker environment. For Linux profiles
   install verified WSL 2 and a separate supported Ubuntu image. Do not
   overwrite existing distributions. Persist progress, offer a restart time
   and recheck consent on resume. Recover by request ID after disconnect.
   A test grant admits only a harmless fixture with a known answer. Check
   source refusal, resource limits and result return before enabling that
   profile on that ring. Invalidate readiness when relevant policy, runtime
   or isolation evidence changes.
6. **Manage participation.** Show actual consumption and status for every
   ring. Offer “Pause”, “Stop now”, “Disable on this computer”, “Leave ring”
   and “Withdraw computer” with their consequences before confirmation.
   Explain any wait for a job to finish or a disconnected machine to respond.

An installer built per customer or per consent window would make a simple
allocation edit depend on another signed binary. Instead, sign each release
once. Bind expiring approvals to installation identity, verified owner,
release compatibility, exact terms and budget revision. On expiry ask for
fresh consent and reuse verified components.

### 2. Bind each job attempt to one ring

| Record | Scope and authority |
| --- | --- |
| Account | Stable person within an identity provider instance. External login links require verified ownership. |
| Ring | Immutable ID, type, steward, owning factory instance or community, eligible source IDs, work classes, data policy, admission rules and terms revision. |
| Membership | Person and ring, admission decision, evidence, accepted terms, status, expiry if applicable and revocation revision. |
| Installation | Device identity, owner, trust tier, policy, qualification state and revocable participation lease. |
| Device plan | One revision for the whole device with total limits, schedule, explicit ring selections and budgets. Each entry references the approving membership and owner decision. |
| Attempt | One job and source, one ring, one selected installation and isolated worker, current revisions, reserved capacity, allowed inputs, result destination and expiry. |

Create the customer's default ring once per immutable factory instance when
the purchase is provisioned. The customer designates stewards. Private rings
are absent from public search. Invitations bind recipient, ring, issuer,
expiry and one use. Replaying a completed operation only returns its original
status to the authorized requester. Removing a staff affiliation suspends
any admission dependent on it. Departure from a company leaves unrelated
community memberships intact.

A community is an independent source of explicitly published work. A clinic
may submit a synthetic reference-data check to the community if its release
policy allows it. Its private queue remains private. Combining all member
queues would let a routing error expose a customer's inputs.

### 3. Keep the service authoritative

The app, web console and automation use the same versioned operations. The
neutral contract specifies these behaviors and failure states. Client vendors
can choose their own layout and transport.

| Operation | Caller and result |
| --- | --- |
| Discover and review | Anyone can read public descriptions. An authenticated person can inspect their invitations, memberships and device plans. |
| Provision, invite, admit, suspend | The owning factory or its steward acts within one ring. Record the decision, applicable terms and revision. |
| Join, request, accept, leave | The person decides per ring. Return a durable request ID and the current state. |
| Preview and approve a plan | The owner reviews the full proposed device revision and effective limits. Reject stale updates and return the current plan for a new decision. |
| Qualify, reserve, renew, release, accept | Authorized services check the exact ring, installation and attempt. Each operation has a stable identity and an auditable outcome. |
| Pause, resume, withdraw, inspect usage | A contributor controls their own device. Revocation is available from the web if the local host is gone. |

For every mutation bind the authenticated caller, operation ID, scope and
payload digest. Identical retries return the same outcome. Reuse with changed
parameters is a conflict. Store actor, decision, affected IDs, policy revision,
time and reason without invitation secrets, job payloads or personal files.
Owners see their own usage. Stewards see only their own ring's evidence.

### 4. Give each ring a hard ceiling

The owner chooses the total amount to offer after the system reserves capacity
for the person using the computer. The same percentage applies independently
to CPU rate, managed memory and managed storage. Use integer basis points
from 0 to 10,000. For each resource measured in its enforceable units, compute
`floor(device_limit × ring_basis_points / 10000)`. Round down again to the
executor's granularity. Never round a positive fraction up to a full core or
slot. Show the resulting amounts before approval. Show jobs that cannot fit.

For example, a computer offers eight cores of CPU time, 16 GiB of memory,
80 GiB of managed storage and at most three concurrent jobs. These are
example choices for a machine with enough headroom.

| Selected source | Share | CPU cores | Memory | Storage | Max jobs |
| --- | ---: | ---: | ---: | ---: | ---: |
| Clinic A private medXfactory | 50% | 4 | 8 GiB | 40 GiB | 2 |
| medXfactory community | 25% | 2 | 4 GiB | 20 GiB | 1 |
| adXfactory community | 12.5% | 1 | 2 GiB | 10 GiB | 1 |
| codeXfactory community | 12.5% | 1 | 2 GiB | 10 GiB | 1 |

Job limits are independent integer ceilings. In the example, two clinic
jobs and one advertising job exhaust the three slots. The other rings wait.
Removing the advertising ring returns its 12.5% to the owner. A weighted
queue alone could let one ring use all eight cores when others are idle.
Hard ceilings keep the amount shown on screen meaningful.

Use one atomic device plan with a monotonic revision. Reject duplicate ring
IDs, sums above 100%, invalid units and stale edits. Count paused allocations.
Keep unassigned capacity and rounding remainders with the owner. Evaluate
availability at the intersection of device and ring time windows, local
idle and power preferences, and more restrictive device policies. Shrink
limits under host pressure. Recovery never exceeds the last authorized plan.

For each attempt reserve the device and ring counters together, including
runtime overhead and any retained files. Use a single-use reservation tied
to the current plan and attempt. A local supervisor enforces the same limits
across workers. A WSL-wide limit alone cannot enforce independent budgets.
Reject a profile that cannot enforce CPU, memory, storage, concurrency or
isolation. Release counters exactly once after completion and verified
reclamation. Reconcile uncertain state before offering the capacity again.

### 5. Keep consent, dispatch and verification separate

Use the [neutral job envelope](../../specs/neutral-job-envelope/spec.md)
with a versioned companion authorization bound to the immutable job and
attempt. The source authenticates the ring when offering work. The broker
checks the current membership, device revision, scope and lease. The
scheduler checks availability and reserves capacity. The host checks the
same bounds before receiving inputs. Each grant expires no later than any
parent authorization. A worker label, a cached queue, a client-supplied ring
name or a person joining two rings cannot authorize a transfer.

Apply the [three policy checks](../../../ideation/brainstorm/omni-unattended-worker-three-policy-gates.md)
independently. The source permits input release to the actual device trust
tier. The execution provider verifies containment and separates attempt
state. The owning domain verifies the result and current authority before
use. Private customer work requires explicit release even on a private ring.
A volunteer device can run public or release-approved non-sensitive fixtures.
A personal device must never receive restricted work by claiming a managed
identity. Deny rather than retry under a more permissive source.

**Pause** closes admission and allows an already approved attempt to drain
until the earlier of its disclosed deadline or grant expiry. **Stop now**
requests immediate local termination and cancels grants. Leaving a ring or
losing membership revokes its grants across devices. Retire scoped workers,
reject late results and purge controlled temporary data under the disclosed
retention policy. Track pending cleanup. An offline machine cannot confirm
a remote stop. Revoke centrally first, stop local execution at loss of
required authority, and require fresh reconciliation on reconnect. No
claim of recovering already disclosed information is possible.

## Risks / Trade-offs

| Risk | Mitigation and evidence |
| --- | --- |
| A malicious contributor misreports device state | Restrict release before sending any bytes. Validate candidate outputs independently. Exercise a forged report with synthetic inputs. |
| A hostile workload or mixed tenancy exposes another ring | Require qualified per-attempt isolation, separate storage and identities, narrow input and output paths, and denial when isolation cannot be demonstrated. |
| A staff departure or policy change races a cached job | Recheck membership, terms, owner revision and eligibility before input release and result acceptance. Test revocation while queued, running and disconnected. |
| Device limits are too small or leave capacity unused | Preview feasible jobs, report the binding limit and allow deliberate edits. No automatic borrowing in this version. |
| A volunteer confuses joining a community with sharing business data | Show the exact source and data policy at consent. Keep private work out of community queues even when the same person administers both. |

## Migration Plan

1. **Neutral proposal and conformance.** Review the four deltas and hand
   approved scope to one openXfactory Spec Kit feature. Define versioned
   records, compatibility examples and executable acceptance checks. Preserve
   today's enrollment exchange for existing clients. Never insert unknown
   fields into a closed v1 record or identify a public user as an engineer.
2. **Independent implementation handoffs.** The identity provider handles
   human signup. xFactory-Installer owns the signed client. OpsXfactory and
   CloudPC-Install own managed delivery and prerequisites. The enrollment
   broker and OmniWorker-Install own installation, leases, worker lifecycle
   and local enforcement. Omnigate dispatch and participating factory owners
   own matching, input release and domain verification. Each accepts a
   compatible version explicitly before activation.
3. **Compatibility gate.** Use one enrollment authority with explicit
   version negotiation. A new profile must support verified contributors,
   device-specific consent and multiple logical ring bindings under one
   host lease. Introduce it only through a separately approved successor
   to the [ratified broker contract](../add-worker-enrollment-broker/proposal.md).
   Preserve restrictions on volunteer credentials and runner segregation.
   Older clients and existing fleet leases receive zero implicit ring rights.
   Unsupported clients cannot fall back to generic runner access.
4. **Qualification.** Prove two isolated synthetic customers and three
   communities, then a consenting personal device and a separately approved
   managed pilot. Check install, update, restart, budget races, cross-ring
   denial, exit and restore. Retain sanitized receipts and owner-visible
   explanations. Each factory decides whether to activate its own rings.
5. **Rollback.** Freeze new joins and grants, revoke the affected version,
   stop or expire existing attempts, reject late results, reconcile capacity
   and confirm cleanup. Restore a previously verified version only if it
   honors current restrictions. Preserve unrelated installations and data.
   Resume after fresh authorization and qualification.
