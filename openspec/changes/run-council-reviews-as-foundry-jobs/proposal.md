---
Status: draft
Authored: 2026-12-28
Kind: governance
code_surface: none (this change adds requirement text only; openXmind, omniGate and openBot build the behavior under their own changes)
target_release: implemented (no contract bundle is cut)
sequenced_after: [renew-resolved-council-protocol, define-foundry-orchestration]
---

# Run each council review as a Foundry job

## Why

xMind asks AI reviewers for an opinion before some decisions. Today a GitHub workflow
starts Claude Code directly for each reviewer, so the review, the agent and the way it
is started are tied together. Changing one means editing that workflow.

The ratified [council protocol](../renew-resolved-council-protocol/proposal.md) already
gives every reviewer its own assignment, its own job and a signed return. It does not
say what runs that job. The local `define-foundry-orchestration` draft describes a
platform that can.

## What Changes

A **reviewer adapter** in xMind turns each reviewer's assignment into one Foundry job
and returns the signed opinion. xMind decides who reviews and what counts. The Foundry
decides where the job runs.

| | Today | Proposed |
| --- | --- | --- |
| Who starts a review | A GitHub workflow | The reviewer adapter, through omniGate |
| Jobs | One job runs every reviewer | One job for each reviewer |
| Agent | Claude Code, named in the workflow | Any approved agent and model |
| Who signs | A script in the shared job | openBot, with a new key for each job |
| Who decides | The approval service | No change |

- **The agent only reads and answers.** It gets the evidence, no tools and no keys.
- **Reviewers stay separate.** None of them sees another's opinion.
- **Reviews do not need reviews.** A standing policy approves review jobs, so asking for
  a review cannot start an endless chain.
- **A missing opinion is never filled in.** If a reviewer fails, the review fails and
  must be asked for again. xMind does that once by itself.

- **People are not given routine tasks.** Hermes checks omniGate automatically and sends
  alerts. The review policy renews itself if nothing changed.

## Capabilities

### New Capabilities

- [`council-review-execution`](specs/council-review-execution/spec.md) sets how a
  reviewer's assignment becomes a Foundry job and how the opinion comes back.

### Modified Capabilities

None.

## Impact

- **The council protocol does not change.** Its `governed_broker_job` holder kind already
  allows a job that does not run on GitHub.
- **Asking for a review stays on GitHub for now.** The council protocol ties that step to
  a named GitHub workflow. Moving it needs a separate change to that protocol.
- **Hermes** keeps checking signatures, membership and agreement. It must also
  check omniGate automatically before trusting it to say which job is which.
- **openXmind** holds the adapter's code. Shared rules stay here.
- **openBot** needs a reviewer profile and a signer that the agent cannot reach.

This waits for the new council protocol to be active and for the Foundry to run jobs. The
current GitHub path stays until then. This draft turns nothing on. See the
[design](design.md) and [tasks](tasks.md).
