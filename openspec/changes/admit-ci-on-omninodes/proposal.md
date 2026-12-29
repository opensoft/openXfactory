---
Status: ratified
Ratified: 2026-12-29 by Brett Heap at 7510684ad (review/ratification.md)
Authored: 2026-12-29
Kind: governance
code_surface: none (this change edits requirement text only; omniGate, omniManager and the pool service build the behavior under their own changes)
target_release: implemented (no contract bundle is cut)
sequenced_after: [add-clearing-dispatch-boundary, add-worker-enrollment-broker]
---

# Let approved CI run on omniNodes

## Why

An **omniNode** is a machine on which **omniManager** starts only the factory work that
**omniGate** has placed. A factory wants to run its ordinary CI there: the checks that a code
host such as GitHub starts from a workflow file.

Two ratified rules prevent it:

- The [clearing boundary](../add-clearing-dispatch-boundary/specs/clearing-dispatch-boundary/spec.md)
  lets one clearing workflow start work on a governed machine, and that machine may never receive
  a credential for the repository the work came from. CI has to check that repository out.
- The [enrollment rule](../add-worker-enrollment-broker/specs/worker-enrollment-broker/spec.md)
  lets only the Enrollment Broker create GitHub runner registrations. A runner pool needs a new
  one for each job.

Brett Heap decided on 2026-12-27 to amend both, within limits.

## What Changes

| | Today | With this change |
| --- | --- | --- |
| Governed machines | Work arrives only through clearing | **No change** |
| omniNodes | Not mentioned | A separate class. Approved CI arrives through omniGate |
| One machine as both | Not addressed | Refused |
| Who approves CI | No rule for omniNodes | The Foundry owner, once per repository and workflow, with limits and an end date |
| Repository credentials | Never on a governed machine | On an omniNode, only the job's own token, and only until the job ends |
| Runner registrations | Only the broker creates them | A factory's pool service may also create **one-job** registrations for its own pool |
| Which machines may work | The broker decides, through the lease | **No change** |

Agent work keeps its own approval route. A standing approval covers CI and nothing else.

## What gets weaker

- **CI results skip clearing's hosted check.** A CI job reports its result to the code host itself,
  as CI does on any runner. Work on governed machines still goes through that check.
- **A second component can create registrations.** GitHub has
  [one permission for all runner management](https://docs.github.com/en/rest/authentication/permissions-required-for-github-apps)
  in an organization. An App that can create one-job registrations can also create standing ones,
  remove runners and change runner groups. The rule therefore limits the App to one organization,
  forbids those other acts and requires a daily comparison that would show them.
- **A pull request brings its own copy of the workflow file.** Its author can change what the job
  does. The approval has to name who may start such a job.

## What this change does not do

- It converts no machine, creates no App and approves no CI.
- It does not let the broker issue a lease without a GitHub registration. The enrollment rule still
  pairs the two. [PR #1389](https://github.com/opensoft/openXfactory/pull/1389) drafts a successor.
- It adds no exception to needing a lease. [PR #1404](https://github.com/opensoft/openXfactory/pull/1404)
  drafts one for first tests.

## Capabilities

### New Capabilities

- `omninode-ci-admission`: how approved CI reaches an omniNode, and what the job may hold there.

### Modified Capabilities

- `clearing-dispatch-boundary`: says that an omniNode is not a governed execution host.
- `worker-enrollment-broker`: allows one-job registrations by a pool service.

## Impact

Requirement text only. Existing governed hosts, runner groups, the clearing workflow, its register
and existing enrolled workers do not change.
