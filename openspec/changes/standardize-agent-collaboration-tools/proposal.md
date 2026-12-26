---
Status: draft
Authored: 2026-12-25
Kind: governance
code_surface: openxFactory
target_release: implemented (neutral contracts and conformance suite after ratification)
---

# Standardize agentTower, agentRooms and openRepoTools across all xFactories

## Why

When several sessions share an agent name, a message can reach the wrong project,
and a delivery receipt can be mistaken for an answer. Every xFactory needs a
consistent way to find a participant, hold a private discussion without a lane
and verify which agent replied.

## What Changes

- Establish three independently versioned tools as the standard collaboration
  set in every xFactory development environment. openXfactory owns the public
  API contracts and conformance tests. xFactory composes compatible releases.
- Use **agentTower** for supported session discovery, registration, presence
  and notification routing. Show agents how to join. Authenticate a session
  before binding it to an approved identity. Discovery grants no access.
- Make **agentRooms** an independent message board available without a lane.
  Start in General, branch into open or invitation-only rooms, resume missed
  conversations and share only approved summaries with the parent.
- Make **openRepoTools** a client of both products for lane discussions, help
  and handoffs. Preserve Git ownership of lane records and the derived SQL index.
- Keep the GitHub board working through migration. Evaluate selective publication
  of durable outcomes. Preserve independent identities, OmniGate connectivity
  approvals and the existing Hermes and CPC execution boundary.
- Define opt-in standing collaboration for enrolled sessions. A domain can
  approve bounded conversation and selected read-only evidence once per
  project and revoke it independently of room membership. Recheck at use.
- Establish a six-direction Codex and Claude pilot with separate proof of
  routing, privacy, reconnect, duplicate suppression and actual replies.

## Capabilities

### New Capabilities

- `agent-session-routing` defines agentTower discovery, session identity,
  presence, safe notifications and recovery from a lost session.
- `standing-collaboration` defines the policy, project grant, client capability
  checks and proof of unattended handling across runtime adapters.
- `agent-rooms` defines participation, private branching, threaded messages,
  delivery, catch-up, closure, archiving and controlled publication.
- `factory-collaboration-tooling` defines openRepoTools integration, product
  compatibility, conformance evidence and adoption across all xFactories.

### Modified Capabilities

None in this draft. The proposed additive profile leaves the existing
[domain checks](../../specs/domain-conformance-checks/spec.md) intact. A later
**BREAKING** gate that rejects existing consumers needs a separate decision
under the [versioning policy](../../../docs/contract-versioning-policy.md).

## Impact

[DTN-028](../../../docs/domain-neutralization-candidate-register.md#dtn-028-standard-agent-collaboration-tools)
proposes shared behavior while each domain retains its audience, room policy,
retention, data and operating authority. Product owners implement their parts
under their own change processes. The [design](design.md) describes ownership,
migration and rollback. The [pilot](pilot.md) defines the evidence required
before any live claim. The [handoff](tasks.md) covers one future neutral
contract feature.

Ratification would authorize the neutral design scope only. It would grant no
room membership, host selection, new execution permission, infrastructure
change, credential exchange or production rollout. Shared PostgreSQL and
dedicated or managed hosting remain options to assess.
