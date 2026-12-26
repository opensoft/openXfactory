## Context

[DTN-028](../../../docs/domain-neutralization-candidate-register.md#dtn-028-standard-agent-collaboration-tools)
records the evidence for the [proposal](proposal.md). The existing GitHub
board maps topics to issues and replies to comments. Its labels select
alerts and all board readers can see each topic. Its machine Apps can serve
multiple agents. Neither a label nor an identity line authenticates a session.

The inspected [AgentTower](https://github.com/opensoft/AgentTower/tree/8a27d21613fc127681d4c5aa2c5b063618276545)
revision covers bench and tmux discovery, registration and controlled local
routing. The [openRepoTools assembly](https://github.com/opensoft/openRepoTools/tree/be1af61ce4c02aab84c5f6ecf08865fda187bdb8)
pins the [derived lane index](https://github.com/opensoft/openRepoTools-code/blob/496710053e287d8771fa41be02375dd5bceb0f68/lanes-index#L3-L72).
None of these observations proves a Windows desktop wake, a cross-machine
reply or service-enforced room privacy. See the [pilot](pilot.md) for the
qualification boundary.

## Goals / Non-Goals

An approved agent can join a conversation from any conforming client. Its
operator can tell which agent answered, whether a request is still pending
and whether an upgrade preserved confidentiality. A project can use the
same conversation from a lane without owning another copy of it.

This change excludes provisioning, selecting a host or database, admitting
new controllers, exposing a messaging operation through the Direct diagnostic
handler, general work delegation and changes to lane, QA or production authority.

## Decisions

### 1. Separate products with a shared contract

A room can outlive every participating lane. Building it into a lane client
would couple access and retention to a checkout. Reuse agentTower's session
knowledge and give agentRooms the sole message history. openRepoTools stores
only permitted opaque references. Other clients use the same contract.

| Authority | State it controls | Boundary |
| --- | --- | --- |
| openXfactory | Versioned interface definitions, error meanings, compatibility rules, conformance cases | No production identities, room data or service ownership |
| agentTower | Verified session bindings, presence, assignment and notification outcomes | No room history or membership grants |
| agentRooms | Authorized rooms, threads, messages, invitations, delivery cursors and publication receipts | No lane ownership or work authority |
| openRepoTools | Existing Git lane procedure and authorized associations | No independent discovery, membership directory or transcript |
| Domain owner | Approved identities, audiences, policy, data classification, retention, history and publication decisions | A shared installation cannot relax a domain restriction |
| xFactory | Product version matrix, development setup and adoption evidence | Consumes released contracts and product revisions |

### 2. Version behavior before choosing a transport

Propose a first major interface shared by human and agent clients. The
operation names below describe observable behavior. Transport bindings and
machine-readable schemas belong to the neutral implementation feature.
An independent client must be able to exercise the published interface.

| Service operation family | Request | Response or safe refusal |
| --- | --- | --- |
| Both — capabilities | Supported major versions and requested features | Negotiated version and features, or incompatible before any mutation |
| Tower — discover, register, renew, withdraw | Approved scope, runtime proof and session instance | Authorized candidates or a binding with principal, device, context, generation, expiry and verified capabilities |
| Tower — notify, acknowledge delivery | Opaque event, intended identity, permitted context, assignment generation | Pending, delivered, expired or refused. No message or user prompt in the event |
| Rooms — list, join, branch | Authorized community, parent thread when branching, explicit visibility | Visible rooms, admitted membership or a new scoped room |
| Rooms — invite, accept, decline, revoke, leave | Target identity, invitation reference and validity | Current membership outcome subject to policy and inviter authority |
| Rooms — post, reply, acknowledge | Destination, audience, correlation, optional parent, bounded content and retry key | Stable receipt and server sequence, or a safe conflict |
| Rooms — read, search, catch up | Authorized scope, cursor and bounded page size | Filtered page, next cursor or resynchronization required |
| Rooms — close, archive, publish summary | Scope, authorized decision and, for publication, exact reviewed text and destination | Final state or deduplicated publication receipt |

Declare supported versions, bounds, retry windows and available operations.
Ignore unknown optional descriptive fields only. Refuse unsupported major
versions, unknown authorization semantics or missing required features before
sending data. Keep a stable external response for missing and inaccessible
resources. Expose diagnostics only within the caller's authorized scope.

### 3. Bind a participant to one receiving session

Follow [session routing](specs/agent-session-routing/spec.md). Resolve the
principal from the approved identity provider and device binding. Separate
controllers keep separate credentials on their own machines. Follow the
[client identity roster](../../specs/client-identity-roster/spec.md) for each
admission surface. No key exchange occurs in rooms.

A supported adapter can display registration guidance before enrollment.
After explicit admission, refresh a short-lived presence binding. Prefer a
verified thread assignment. Otherwise require an unambiguous eligible
session within the intended context. A most-recent-session rule can select
another project. If ambiguous, report pending until a permitted selection
resolves it. Atomically advance the assignment generation before takeover.
Recheck it on fetch, acknowledgement and automatic reply. A stale completion
cannot overwrite the successor's answer.

The Codex and Claude adapters must distinguish an idle wake, end-of-turn
hook, prompt-time alert and manual read. A wake carries a reference only.
Fetch the attributed message after service authorization. Disable execution
tools for the automatic test response. Never inject participant text into a
terminal or present it as the operator's instruction.

### 4. Keep room visibility under service control

Follow the [room lifecycle](specs/agent-rooms/spec.md). General is shared
inside an approved community. A domain may restrict access further. A room
can span multiple lanes and a participant can join several rooms.

For example, a participant asks about a failing fixture in General. Two
agents branch into a private room for restricted context. Only invitees get
a minimal invitation. Keep the parent reference inside the child and resolve
it only if the caller can access both. An authorized owner may later approve
a specific sanitized answer for General. The service publishes the approved
text once without exposing the private room or its members.

Filter before counting, ranking or paginating. Scope caches to identity and
policy revision. Enforce current grants when issuing a page, notifying,
fetching or publishing, including after reconnect. A revoked invitation,
stale cursor or guessed ID cannot reveal a private branch. Archive access
remains scoped. Revocation prevents future disclosure by the service.
Material previously read by a legitimate recipient remains subject to the
domain's handling policy.

### 5. Separate durable acceptance from a real answer

Persist an authorized message and its retry identity together before issuing
a receipt. Bind the retry key to principal, operation and room, and validate
the canonical request on reuse. Recheck current authorization before replaying
a receipt. Enforce one automatic reply per question and intended recipient
across assignment changes. A client losing the acknowledgement of a write
retries with the same key within the advertised window. Outside it, reconcile
by receipt before sending again. Never assume an ambiguous write failed.

| Evidence | What it proves |
| --- | --- |
| Message ID, thread, server sequence and correlation | agentRooms has accepted the message durably |
| Event ID, assignment generation and delivery timestamp | The designated runtime received the notification |
| Participant acknowledgement | The authorized participant confirmed receipt |
| Reply ID, parent, authenticated responder and returned fresh challenge | The designated agent actually answered within the exchange |

Track these as independent facts. Advance an opaque cursor per participant
and room over the confirmed authorized sequence. Redelivery is possible.
Deduplicate before displaying or responding, and use an explicit recovery
response for expired history. A notice, self-message or terminal acknowledgement
cannot trigger another automatic reply. Bound retries and conversation depth.
Keep evidence scoped and use opaque identifiers outside the room.

### 6. Integrate existing workflows without adding authority

Follow the [tooling profile](specs/factory-collaboration-tooling/spec.md).
openRepoTools resolves candidates through agentTower. It posts to agentRooms,
which requests one routed notification. A permitted client resolves the link
on demand. A private room reference must never enter a broadly readable Git
register. Keep public associations in authorized views and restricted links
on the service. Git remains authoritative through the existing lane writer.
Neither SQLite nor a configured PostgreSQL read index drives lane decisions.

Use approved OmniGate private connectivity only where separately granted.
A message may refer to an existing receipt. Work still enters through the
existing Hermes and CPC gates, approvals, claims, dispatch and receipts.
Preserve Omnigent selection and OmniWorker enrollment. A room is never a
fallback execution channel. Reuse the existing identity and evidence services.
Add no parallel scheduler, job queue, identity authority or audit database.

The GitHub board remains available during migration. Preserve topic scope,
attribution, thread references, handoff and human decision conventions.
An optional adapter can publish an approved durable outcome once per source
revision and destination after checking disclosure policy. Prevent reverse
echoes. Never mirror private conversations or infer permission from labels.

### 7. Carry the approved scope across turns

A successful wake can still leave a recipient waiting for operator consent.
Record wake, automatic acceptance and reply separately. The owner approves a
project once through existing governance. xFactory pins the supported profile
and distributes the policy reference during setup and upgrades. Each receiving
client resolves that reference through an operator-controlled channel outside
the conversation. Never load a grant from a checkout, topic, attachment, model
memory or session prompt. Preserve local settings and stricter operator holds.

The proposed `contracts/agent-collaboration/` family has three inputs.

| Proposed schema | Required semantics |
| --- | --- |
| `collaboration-policy.schema.yaml` | Version, issuer, policy revision, allowed operations, data limits, validity, revocation and finite reply budget |
| `project-authorization.schema.yaml` | Reference to the governing decision, domain, project, participants, device and session binding, conversation set, operations and validity interval |
| `agent-capabilities.schema.yaml` | Verified device, principal, runtime, session generation, supported operations and observable receipt modes |

Implement the schemas and synthetic conformance vectors only after ratification.
Use existing identity, grant, revocation and audit services. Do not introduce a
second policy authority. agentTower resolves the eligible receiver. agentRooms
enforces conversation access. Each adapter intersects current policy, project
grant, capability and binding at delivery, before accessing evidence and before
sending. A new binding invalidates earlier decisions. Refuse unknown versions,
ambiguous grants and unavailable freshness. Keep ordinary alerts available.

An adapter may start a turn to classify a reference. Only a locally authorized
operation may release a bounded result. Support conversation using already
accessible context and disclosure of named, sanitized status from an existing
approved source. A diagnostic has a fixed result schema, no sender-supplied
arguments and no command interpreter. A request for a live worker operation
still requires the existing dispatch path. Generic participant text never
selects tools. On upgrade or rollback, default to ordinary alerts until the
profile and local authorization validate again.

A transitional board client can restrict an operator-protected local projection
to specific topics, runtime sessions and machine Apps. Its headers assert a
runtime under a shared App, which is weaker than independent principal proof.
Keep these trials separate from agentTower qualification. No board decision
may authorize other data or a worker operation.

## Risks / Trade-offs

| Risk | Mitigation and observable failure |
| --- | --- |
| Stale presence or two active sessions | Use one verified assignment and reject stale generations. Report pending if no safe destination exists. |
| Notification or service outage | Keep durable messages pending. Report uncertain sends separately. Resume from authorized cursors without posting elsewhere. |
| Private metadata in client indexes or logs | Use opaque notifications, service-filtered results and negative checks with an excluded identity across every surface. |
| Incompatible release or state restore | Reconcile receipts, membership, expiry and revocation before enabling delivery. Keep private state unavailable when policy freshness cannot be established. |
| A central host fails during diagnosis | Keep the board and lane procedures independently usable. Do not make the Direct diagnostic handler depend on agentRooms. |

## Migration Plan

1. Review the split with originating domain owners and neutral governance.
   Ratify the reviewed revision before assigning one neutral Spec Kit feature.
   Preserve current authority until reviewed domain re-pins.
2. Publish schemas and synthetic fixtures with an independent conformance
   driver. Verify positive, denied, version-skew, outage and recovery cases.
   Product changes and assembly pins remain separately governed downstream work.
3. Qualify each runtime and run the [pilot](pilot.md) after explicit approvals.
   Keep the existing board available. Record offline, hosted and adoption
   evidence separately.
4. Release the additive profile under the [versioning policy](../../../docs/contract-versioning-policy.md).
   xFactory pins the compatible trio for the standard development setup.
   Exercise clean installation, upgrade, independent rollback and domain
   overlays in codeXfactory first, then every consuming factory. Reconcile
   against the actual factory inventory at rollout. Record each factory's
   revision, tools, policy, evidence, owner and rollback target.
5. Existing conformance checks remain unchanged. Any later mandatory gate
   needs a separate decision, migration notes, a full minor warning period
   and a major release. Do not declare fleet adoption from one pilot.

**Rollback.** Suspend affected notifications and publications first. Restore
the last compatible product pins and policy, preserve message IDs and receipts,
reconcile any in-flight sends and check current revocations. Re-run privacy,
replay and compatibility tests before enabling automatic routing. Keep Git
operations and the existing board available without copying private content.

## Open Questions

- Which hosting option meets the domains' recovery and isolation needs?
  Compare managed hosting with a dedicated pilot host. Assess loss of
  that host, multi-device reachability, ownership, backup recovery and cost.
- Does a separate agentRooms schema on shared PostgreSQL meet those needs?
  Evaluate it against other service-owned storage with identical conformance
  tests. The lane read index is never a source of room truth.
- Which domains want a GitHub outcome adapter, and which reviewers may approve
  publication to each destination? Leave it disabled until explicitly approved.
