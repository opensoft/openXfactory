# DTN-027 approved inputs

Status: record
Kind: verification

On 2026-12-21 Brett Heap ratified the opt-in profile and three pilot plans.
The [decision](../../../openspec/changes/standardize-headless-api-first-factories/review/ratification.md)
pins commit `990ef6ef921613ff839fae81eda6350d1a6ee6aa`, tree
`adff605c25f0b64f05dc6dbdbe1717b1428dfbaa` and inventory SHA-256
`6c06273da4cbee68100721eae22e40343501dc1d25b5de47cb386347b3f72d56`.
All 13 file digests match their Git blobs at that commit. Reproduce with
`python3 -m pytest -q tests/headless_profile/test_baseline.py` in a full checkout.
The corrected section boundary in the later handoff restores the synthetic refusal
to the parser. The approved inventory remains immutable.

| Observation from 2026-12-20 | Boundary |
| --- | --- |
| codeXfactory `87fbfb041b020df052dbcc8888bf9e67ed5791c8` | Independent services and replacement client rehearsal |
| opsXfactory `bdc8563623bb94288aa2651e64eae31718c76566` | Report delivery shares the console process |
| medXfactory `1ec3776d119407886dbd3d5403bd9dafd9835b10` | Subject, organization and domain authority restrict proposed work |

No deployment, pilot acceptance, managed action, real-data use, bundle release,
adapter removal or mandate follows from this verification. See [ownership](ownership.md).
