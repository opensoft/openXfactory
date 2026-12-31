---
Status: draft
Authored: 2026-12-27
Kind: governance
code_surface: none (this change edits requirement and guidance text only; openBot builds the behavior under its own change)
target_release: implemented (no contract bundle is cut)
---

# Let a key broker hold a model key for an agent

## Why

The released
[worker credential rule](../../specs/credential-contracts/spec.md) has one way to give
a job its model key. The job fetches a long-lived key from the vault, and the key lives
in the job's environment until the job ends.

The [Foundry draft](../define-foundry-orchestration/proposal.md) runs agents a second
way. An agent in **openBot** never holds the key. It sends each model call to a **key
broker** outside its environment, and the broker adds the key. The released rule does
not allow this, so no openBot worker can be approved until it changes.

## What Changes

A worker lane may choose one of two ways to use a model key.

| | Delivery into the job (today) | Held by a key broker (new) |
| --- | --- | --- |
| Who has the key | The job | The key broker. The agent never sees it. |
| Who gets it | The runner, with its own identity | The key broker, with its own identity |
| Where it lives | The job's environment, until the job ends | The key broker's memory, until the attempt ends |
| Allowed form | A long-lived key that does not rotate itself | A long-lived key, a key with a fixed expiry or a short-lived token |
| Refreshable login files | Refused | Refused |
| How to rotate | One vault write | One vault write. A short-lived token is simply replaced. |
| Audit | The vault's access log | The vault's or provider's log, plus one record for each call |

- **Existing lanes do not change.** A lane that names no choice keeps today's delivery.
- **One trial machine may start without a vault identity.** For at most 30 days, one
  named machine may keep a trial key in a file that only the key broker's account and
  the machine's administrators can read. The key is made for the trial, expires at the
  provider and has a spending limit there. The trial uses no protected data. After that
  the broker must use its own identity, unless the owner approves a new trial and records
  why the identity is still missing.
- **One grant covers one job.** The factory's credential broker issues it after approval.
  If the machine loses contact, the last check counts until the grant or the job's offline
  limit ends.
- **Only model keys are covered.** Letting a broker use other service keys needs its
  own change.

Providers already offer the shorter-lived forms. Anthropic, for example, supports
[keys with a fixed expiry](https://platform.claude.com/docs/en/manage-claude/api-keys#key-expiration)
and [short-lived tokens](https://platform.claude.com/docs/en/manage-claude/workload-identity-federation)
issued to a workload's own identity.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`credential-contracts`](specs/credential-contracts/spec.md)
  - Changes "Worker credentials are distributed by reference into ephemeral job scope"
    so that a lane may name a key broker instead. All of its current text stays.
  - Adds "A key broker uses a model credential without giving it to the agent".
  - Adds "A trial machine may hold a key broker's credential in a protected file".

## Impact

- **No schema changes.** The existing records already name a secret reference, the system
  that uses it and the identity that fetches it. The existing grant already names an
  issuer, an approver, an expiry and an audit reference.
- **openBot** fetches the key, keeps it from the agent, records each call and enforces
  the trial rule. That work and its tests belong to openBot.
- **The Foundry draft** depends on this rule before it qualifies an openBot worker. It
  keeps its own rules for spending caps, approved models and data.
- **Enrolled hosts** may store no new secret for this. Their owners must decide how a
  key broker there proves its identity before one runs on a governed machine.
- **The [credential access model](../../../docs/credential-access-model.md)** needs a
  short section on both choices and the trial.

A key broker is not one of the other brokers in this estate. The Enrollment Broker
issues leases. A credential broker issues grants. The dashboard's model provider broker
hands a token to its caller, and a key broker never does. Their rules stay as they are.

## Settled Questions

The owner settled the first question on December 27, 2026 and the second on December 29,
2026 (Pacific time). No questions remain open.

| Question | Answer |
| --- | --- |
| May the trial key sit in a protected file? | Yes, on one named machine for at most 30 days, within the limits above. After that the key broker needs its own identity. |
| May a second trial be approved? | Yes, with a new approval that says why the identity is still missing |

These answers settle the rule. They approve no key, machine or trial, and each trial still
needs its own approval. See the
[review and delivery tasks](tasks.md).
