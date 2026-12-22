# Source and owner reconciliation

Status: record
Kind: verification

On 2026-12-21 the [register](../../../docs/domain-neutralization-candidate-register.md)
matched these Git revisions. Recompute each digest in the owning repository with
`git show REV:PATH | sha256sum` using the full file at the cited revision.

| Source | File | SHA-256 |
| --- | --- | --- |
| codeXfactory `87fbfb041b020df052dbcc8888bf9e67ed5791c8` | specs/350-headless-factory/plan.md | `989f10fece638382aefd20c2ba92385351a46d340d787af8e36724cf1e9f6e40` |
| same | specs/350-headless-factory/tasks.md | `2a4778938d898d883690b59823a051aaeedfc06886c52ccd4252e0dfc77197da` |
| opsXfactory `bdc8563623bb94288aa2651e64eae31718c76566` | deploy/console/server.py | `a1c376489933cb0995222b540208279689e88353e80d90229ea82f8dc779c8b6` |
| same | specs/053-cross-client-views/spec.md | `2d26f1d5609cfac939a98a952db8f207cbc2fee8b0899f46cb750e6a202aafcc` |
| medXfactory `1ec3776d119407886dbd3d5403bd9dafd9835b10` | README.md | `49fdaecf8e806fb7b21f5656a453f500b3db701352e8939971c63b6c1053f866` |
| same | docs/omnigent-trigger-boundary.md | `721df6920d832193c233ab970d5d6576c25dc7c290164bfa2b125f11f2556685` |

openXfactory owns neutral contracts, tables, interpreters, checks and fixtures.
Each domain owns adoption, API, policy, data, workers, clients and pilot evidence.
The managing factory executes accepted requests for registered managed subjects.

Pilot entry is blocked pending a reviewed current inventory from each owner.
The engineering and operations primary checkouts at 5ade04a4 and d5036247 lack
the cited paths. Refresh both against the intended candidates. The engineering
feature at f82ebefa changed the tasks record since the observation. Require R1–R10
closure and integrated requalification for Portfolio. Operations must qualify
collector ownership and report isolation. The medical checkout matches both
observations and still requires owner approval for synthetic scope and custody.
