# Omnigate Rings offline qualification

Status: record
Kind: verification
Date: 2026-12-24

The openXfactory contract suite tested revision `6ac7e2503d83d8df1b7667f8da8d2a92e77552b7`.
The [comparison record](conformance.json) lists tool versions and SHA-256
digests for the readers, schemas, coverage and [case inventory](../../../scripts/omnigate_rings/data/cases/index.json).
The inventory pins each synthetic input and expected report independently.
To reproduce `tested_source_sha256`, serialize the record's `digests` object
as UTF-8 JSON with sorted keys, no whitespace between tokens and no trailing
newline. Compute SHA-256 over those bytes. This identifies the tested files
even when a checkout lacks the full Git history.
The [walkthrough](../../../openspec/changes/add-omnigate-rings/review/walkthrough.md)
records the owner and steward decisions.

| Evidence | Observed outcome |
| --- | --- |
| 36 source scenarios and four additional families | 90 variants, 144 ordered steps, zero differences between the expected reports and the two readers |
| Personal and managed intake | A person can verify before owning a device. Installation alone leaves work disabled. Missing approval and an unverified update cannot progress. |
| Two customer instances and three communities | Unauthorized sources, foreign results and missing isolation are rejected. Controls on one device preserve unrelated selections. |
| Device limits | Four-way and partial budgets agree down to individual units. Two real threads contending for the last slot produced one winner. Replaying a successful operation charged it once. |
| Withdrawal and recovery | A reduction blocks new grants until reconciliation. Offline withdrawal blocks renewal. Unknown termination retains capacity. Retained bytes remain charged after termination. |
| Existing enrollment | Both strict upstream validators pass. The original fleet and volunteer samples retain their digests. Legacy profiles acquire no ring rights. |
| Negative controls | Removing a case, adding an accepted result or field, and changing a charge by one all failed comparison or inventory checks. Removing the second reader failed the harness. |

## Reproduce

Run the [quickstart](../quickstart.md) at the feature root's enclosing repository
using the CI Python lock and Node.js 22. Compare the CLI totals to the record.

```sh
python3 scripts/validate-omnigate-rings.py --all --compare
python3 -m pytest -q tests/omnigate_rings
```

The [Python CLI](../../../scripts/validate-omnigate-rings.py) validates input
shape, references and inventory before replay. The [Node reader](../../../tests/omnigate_rings/independent/read.mjs)
receives one validated input on standard input. It computes its own decisions
and resource totals. Neither reader consumes the expected observations.

The full report is synthetic test evidence for maintainers. Only the projected
view represents a caller's report. The event actor and facts stand in for
verified service evidence. A live client cannot establish these facts itself.
The model serializes per-process decisions and uses explicit clock offsets.
Separate pilots must prove operating system enforcement, service durability,
cross-host arbitration and real identity and data-release checks.

## Review dispositions

The integration checks identified stale eligibility after reconnect, invalid
qualification, a pause lost during a reduction, pre-install participation,
operation-specific payload fields and drift in the published example. The
[transition tests](../../../tests/omnigate_rings/test_transition_controls.py)
cover these corrections. The approved design and four source deltas are unchanged.
The package remains a candidate until a coordinated release and separate owner decisions.
