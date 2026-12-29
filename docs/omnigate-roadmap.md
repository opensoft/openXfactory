# omniGate roadmap

Status: draft
Kind: architecture
Repository context: openxFactory
Purpose: say what the first omniGate version does and in which order the rest follows.

**omniGate** decides which worker and machine run an approved job. This page is a plan. It
approves nothing, and the omniGate service is not built yet. It moves to the `omniGate` repository
once that exists, and this page will then link to it.

## First version (MVP)

The first version is a real omniGate service with fakes around it. The caller, approvals, worker
records, launcher and machines are stand-ins. It runs without the rest of the Foundry and can't
start real work.

It is done when these pass:

- A normal job runs from start to finish.
- The same request sent twice starts one job.
- Two jobs competing for the last place start only one.
- An approval withdrawn just before the start stops the job.
- A reused, expired or wrong-machine permit is refused.
- A lost answer or a restart during a job never causes a second start.
- The same tests pass with made-up settings for three different kinds of factory.

## Order of work

| Stage | Result | Finished when |
| --- | --- | --- |
| 0. Agree | The [omniGate repositories](https://github.com/opensoft/openXfactory/pull/1414) and [omniGate-Install](../openspec/changes/add-omnigate-install-repository/proposal.md) are ratified and created | A fresh checkout of each passes its checks |
| 1. Ring rules | The existing ring rule tests run from omniGate's own code | Results match the current ones |
| 2. MVP | The service works with stand-ins | The tests above pass |
| 3. Install | A client can install omniGate from a release | A clean install, an upgrade and a rollback each pass |
| 4. Simple CI | One approved test command runs on one exact commit, on one real machine, started by hand | The result is right, no keys were used and nothing is left behind |
| 5. GitHub, one repository | GitHub Actions sends one test repository's jobs through omniGate | Each job runs once, and an unapproved job never starts |
| 6. Private repositories | They move over one at a time | Each is steady before the next moves |
| 7. Harder jobs | Jobs that need keys, then Windows jobs | Each kind has its own isolation and tests |
| 8. Public repositories | Contributions from forks run on the client's own machines | One virtual machine per job passes its isolation tests |

## CI keeps GitHub Actions

GitHub keeps the workflows, logs, re-runs and results. A repository opts in by changing its
`runs-on:` line. A GitHub App connects the client's organization to its factory, and omniGate
picks the machine. No machine is registered with GitHub as a standing runner. Each runner takes
one job and is removed.

GitHub decides which waiting job a new runner receives. omniGate therefore checks the job before
its first step and refuses one that it did not approve.

## What each client manages

Every client installs omniGate for itself and manages its own install directory. Its machine
names, addresses, limits, connections and keys stay there. They never belong in this repository or
in any other public one.

## Rules still to write

These affect the format of a job request, so they come before stage 2:

- how urgent a job is
- limits that are stricter for one kind of factory
- outside actions that need approval
- where data may be processed, and special hardware

Selecting omniGate inside the Foundry and using it for other kinds of factory continue as separate
work.
