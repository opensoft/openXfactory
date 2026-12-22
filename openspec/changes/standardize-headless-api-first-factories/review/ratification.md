# DTN-027 owner decision

Status: record
Kind: governance
Recorded: 2026-12-21 UTC

Brett Heap approved the following scope in the working session for
[PR #1383](https://github.com/opensoft/openXfactory/pull/1383).

> Ratify DTN-027 at commit 990ef6ef9 for the opt-in profile and three pilot plans. Lets proceed with the upstream Speckit specification, implementation plan and tasks for all 8 phases.

## What the decision covers

The approved [Option B proposal](../proposal.md) and [eight phases](../design.md#phased-migration-plan)
define an optional API-first profile with independent domains and clients. Shared artifacts are
the role and outcome contracts, offline validator, versioned tracking and recovery tables,
independent Node and Python interpreters, vectors, active conformance driver, lane-only provider
double and opt-in starter. One upstream Spec Kit feature owns the implementation backlog.

- codeXfactory retains Portfolio ownership. Its owner must close R1–R10, dispose of the
  follow-ups and qualify the integrated build. Browser evidence remains independent.
- opsXfactory retains control of report access, collector ownership and operational privileges.
- medXfactory retains clinical authority and custody. Its owner must approve the synthetic
  scope. Hosted, managed and real-data behavior remain unverified.

This approves the profile and pilot plans only. It does not merge the PR, publish a bundle,
change any domain pin, accept a pilot, grant managed or clinical authority, retire an adapter,
or require adoption. The provisional profile must pass the two-language and isolated
conformance gates before landing outside the bundle. An additive release awaits three reports,
dispositions, affected retests and release evidence. A mandatory edition and starter defaults
require a separate decision, a full warning minor and breaking-release controls.

## Exact authority and custody

| Input | Immutable identity |
| --- | --- |
| Approved revision | [990ef6ef921613ff839fae81eda6350d1a6ee6aa](https://github.com/opensoft/openXfactory/commit/990ef6ef921613ff839fae81eda6350d1a6ee6aa) |
| Git tree | `adff605c25f0b64f05dc6dbdbe1717b1428dfbaa` |
| [Inventory of all 13 approved files](packet.sha256) | SHA-256 `6c06273da4cbee68100721eae22e40343501dc1d25b5de47cb386347b3f72d56` |
| Source review and [decision request](decision-request.md) | The inventory binds both records, including the original observations and their revisions. The pending language in the request describes the state before this decision. |
| [Qualification run](https://github.com/opensoft/openXfactory/actions/runs/50707369810) | Test merge `1625bf3b2f24463796615f08e8a4c3e593d5aad4` has the approved tree. Its parents were `b45ffaf51f31ebca47997dcb699fd202cc10348c` and the approved revision. |

Verify the approved bytes from Git at the named revision. The live proposal, handoff and indexes
advance after approval. Never regenerate the historic inventory from those later documents.

```sh
set -eu
rev=990ef6ef921613ff839fae81eda6350d1a6ee6aa
packet=openspec/changes/standardize-headless-api-first-factories/review/packet.sha256
test "$(git show "$rev:$packet" | sha256sum | cut -d' ' -f1)" = 6c06273da4cbee68100721eae22e40343501dc1d25b5de47cb386347b3f72d56
git show "$rev:$packet" | while read -r digest file; do
    test "$(git show "$rev:$file" | sha256sum | cut -d' ' -f1)" = "$digest" || exit 1
done
```

## Editorial correction after the decision

At the approved revision, the pinned CLI parsed 77 of the 78 written scenarios. In
[domain conformance](../specs/domain-conformance-checks/spec.md), the section heading for
modified requirements preceded the final scenario of the added evidence requirement.
Moving that heading immediately before the existing pack requirement associates
“A synthetic result cannot replace required operating evidence” with “Evidence is scoped to
the tested surface”. No requirement, condition or outcome changed. The parsed inventory
must contain 14 added requirements, one modification and all 78 scenarios.
