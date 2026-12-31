---
Status: draft
Authored: 2026-12-27
Kind: governance
code_surface: openxFactory
target_release: implemented (neutral contracts and offline conformance after ratification)
sequenced_after: [define-foundry-orchestration]
---

# Let factories know, trust and develop their digital workers

## Why

A factory should be able to change a worker's model or tools without losing track
of who the worker is or what it has proved it can do.

Consider Atlas W-127, an **omniWorker** that writes Python tests. If a
model upgrade starts treating missing results as passes, Atlas still has
the same history. The factory needs to recognize the behavior change
before it trusts the new configuration with work.

The [Foundry draft](../define-foundry-orchestration/proposal.md)
decides how an approved job runs. This draft decides which worker may be trusted
with it. The rules are shared by omniGate, the Memory Gateway and every domain
factory, so they stay in openXfactory.

## What Changes

- Distinguish [five things about Atlas W-127](design.md#five-definitions-for-atlas).
  The owning factory keeps the **worker identity** and history. A **persona**
  describes character. A **worker profile** defines the work and limits.
  An **agent configuration** specifies how to perform it. An **agent instance**
  runs that configuration within an attempt.
- Apply the [Hermes personality model](design.md#atlas-and-the-hermes-personality-model)
  to discretionary judgment and communication. Keep policy decisions
  independent of voice, memory and prompt instructions.
- Require [behavioral qualification](design.md#behavioral-qualification-tests)
  alongside skill evidence for each agent configuration. Check the exact
  match before reservation and again at permit redemption. The **Domain Forman**
  accepts the evidence and the owner sees disputes and failures. Test each
  configuration once and approve each worker to use it. Safety cases allow no
  failures. Judgment and voice have pass rates. A fixed command has its own
  qualification and runs without an agent.
- Name [two groups of workers](design.md#guilds-and-crews). A **guild** shares the same
  or similar skills. A **crew** comes together for one procedure.
- Match [independent review](design.md#independent-review) to the risk of the
  work. Important work needs another worker on a different model. The Domain,
  Tenant and Subject Formen coordinate reviews and a worker does them.
- Let one worker have [several copies](design.md#check-out-and-check-in), on one node or on
  several. Each has its own number and does one job at a time. The factory's own
  [worker record](design.md#where-the-worker-record-lives) signs each copy out and in.
- Keep what each copy learned apart for the owner to read. For now it changes neither the
  worker nor another copy.
- Record a worker's installation, team, role and subject, so that a job for a team reaches
  exactly the right worker.
- Define [what makes Atlas Atlas](design.md#what-makes-atlas-atlas).
  His factory ID remains stable. His approved memories, learned skills
  and history are part of the worker and develop over time.
- Keep [worker memory](design.md#worker-memory-and-the-memory-gateway)
  with its authorized sources. Use xMesh to supply a fresh, scoped packet
  for each attempt needing context. Show [how Atlas moves](design.md#atlas-moves-between-nodes-and-harnesses)
  between nodes and harnesses while retaining one factory identity.
- Separate a lesson approved for reuse, a procedure released to the
  [skill library](design.md#the-skill-library), a worker's [development
  and qualification](design.md#worker-development) and permission for a job.
- Use a fixed persona on the [first workstation](design.md#the-first-workstation)
  and record lessons without loading them.

## Capabilities

### New Capabilities

- [`worker-identity-and-learning`](specs/worker-identity-and-learning/spec.md)
  defines worker identity, guilds and crews, persona, profiles, agent configurations, worker memory,
  the skill library, worker development, check-out and check-in, independent
  review, and skill and behavioral qualification.

### Modified Capabilities

None. This adds to the existing [Memory Gateway](../../specs/memory-gateway/spec.md)
rules and changes none of its contracts.

## Impact

The first openXfactory deliverable would be versioned records, synthetic examples
and offline tests. Synthetic results test the qualification rules. Each real
configuration needs observed behavior and independent domain acceptance. See the
[review and delivery tasks](tasks.md).

The requirements moved here from the Foundry draft without a change to their words.
Several have since changed to match the owner's answers of December 28, 2026.
Sentences that repeated the Memory Gateway rules were removed, and the rule on
guilds and crews is new. Several describe a check that omniGate performs. The
[design](design.md#4-what-omnigate-checks) lists those checks in one place.

Neither draft is complete alone. The [dependency table](design.md#dependencies-on-other-decisions)
lists what each needs from the other and what other owners must decide.

This draft creates no worker, qualifies no configuration, stores no memory and
authorizes no rollout.
