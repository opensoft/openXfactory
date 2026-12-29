# Omnigate Rings owner decision

Status: record
Kind: governance
Recorded: 2026-12-23 UTC

Brett Heap ratified [add-omnigate-rings](../proposal.md) in the working session
for [PR #1386](https://github.com/opensoft/openXfactory/pull/1386).

> i ratify the omnigate rings proposal. create the speckit feature in openXfactory for the shared contracts.

The decision applies to the proposal head verified at the time of the
instruction. The approved [design](../design.md) and four specification
deltas govern [feature 051](../../../../specs/051-omnigate-ring-contracts/spec.md).
The [scenario map](../../../../specs/051-omnigate-ring-contracts/traceability.md)
identifies whose evidence will establish each outcome.

## Scope of the decision

Anyone may sign up without employment or purchase. An individual may join
several private and community rings and choose a different subset for each
computer. The owner chooses an aggregate budget and hard per-ring ceilings.
Idle and unallocated capacity stays with the owner. Independent decisions
govern installation, membership, selection, data release and result use.

This decision authorizes the upstream shared-contract feature. Independent
GitHub review and merge, successor broker approval, contract publication,
downstream installation, live qualification and adoption remain separate.
No private workload, patient information, operator privilege or live device
is authorized by this record.

## Overlap review

| Existing authority | Disposition |
| --- | --- |
| [Workstation intake](../../../specs/workstation-intake/spec.md) | The managed route preserves the original authorization, Microsoft handoff and both scenarios. The personal choice occurs before intake and honors device restrictions. |
| [Identity brokering](../../../../contracts/identity-brokering/README.md) | Use the verified person and memberships. Only an independent ring decision and device choice may permit work. |
| [Worker enrollment](../../../../contracts/worker-enrollment/README.md) | The closed v1 subject model remains unchanged. A separately approved successor must admit public contributors before activation. Existing leases gain zero ring rights. |
| [Neutral job envelope](../../../specs/neutral-job-envelope/spec.md) | Bind a separate scope decision to one authenticated job attempt. Preserve the existing envelope and the source domain's release and verification decisions. |

## Approved inputs

- Revision [911804c8ad9d9e9e10bc6609d2a28e0d35f0c2f8](https://github.com/opensoft/openXfactory/commit/911804c8ad9d9e9e10bc6609d2a28e0d35f0c2f8)
- Git tree `c12ee9303541daeafecb54723249aa687158b26f`
- [Eight-file inventory](packet.sha256) with SHA-256 `c595ebf6889a03a5409348d25c758db7c6b27db5b2f1a2a0eac48d859b1031e0`

The inventory identifies the files before the status and handoff edits.
Verify it from the repository root against the recorded revision.

```sh
set -eu
rev=911804c8ad9d9e9e10bc6609d2a28e0d35f0c2f8
inventory=openspec/changes/add-omnigate-rings/review/packet.sha256
test "$(git rev-parse "$rev^{tree}")" = c12ee9303541daeafecb54723249aa687158b26f
test "$(sha256sum "$inventory" | cut -d' ' -f1)" = c595ebf6889a03a5409348d25c758db7c6b27db5b2f1a2a0eac48d859b1031e0
test "$(wc -l < "$inventory")" -eq 8
while read -r digest file; do
    test "$(git show "$rev:$file" | sha256sum | cut -d' ' -f1)" = "$digest"
done < "$inventory"
```
