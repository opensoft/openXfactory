# Phase 4 provisional review

Status: record
Kind: verification
Recorded: 2026-12-21 UTC

This is a local fixture candidate for [feature 050](../spec.md). No pilot or
release approval is recorded. T043 requires an approved merge, an independent
read of the realized commit on main and a clean installation at that pin.

## Candidate custody

The [job-side verifier](../../../scripts/headless_profile/pins.py) enumerates
56 inputs at source commit `87843049d9ba8b3bf616a53a654653b55d3eedaa`.
Two builds of the sorted path-to-SHA-256 map produced the same manifest digest
`c72c4291a12fb1207c6e2720b6f9b70d95ad41c6d55db5a3a55d1f8bb809d616`.
The file inventory includes the two interpreters, decision tables, schemas,
vectors, commands, provider observer, starter and synthetic target controls.
The outer approval binds the source commit and manifest digest separately.
The released bundle remains unchanged. Use a separately trusted approval and
withdrawal record before loading a provisional checkout.

## Active checks

The fixture transport uses private job pipes and inherited socket pairs. The driver
enrolls independently and observes submissions and committed effects through its
own provider double. The target uses a temporary SQLite journal, a separately
persisted history and disposable worker processes. No network service, deployed
domain or real credential is involved.

| Control | Required observation |
| --- | --- |
| Flat and nested targets | 53 active scenario identities per model, including all 104 authority combinations and current access after a restart |
| Duplicate target | Reject `duplicate-execution` with two submissions and two committed effects, including a defect limited to H24 |
| Prior receipt or copied proof | Reject `replayed-evidence` or a replayed case or control reference |
| Omitted path | Reject `missing-required-check` before a result can be issued |
| Skipped or missing receipt | Reject the case even if all other cases pass |
| Late worker reply | Release the original reply after the next generation has verified the effect. The old write must fail and the successor’s receipt must survive another restart |
| Interrupted second send | Refuse reuse of a spent fence. Fence above the replacement generation before a further send |
| Partial restore | Reject missing generation or operation history. A refused retry cannot overwrite a silent caller’s accepted work |
| Packaging | Exercise the original four commands, opt in to a separate verified fifth and return to the original four. Reject removing a still-required declaration |

## Local expert review

The pre-PR panel reviewed the branch against `origin/main` at `b45ffaf51`,
focusing on the Phase 4 diff through `b7d0d9b18`. Its findings led to case-specific
effect counts, distinct operation identities, run-bound evidence, public success
checks and explicit source and environment binding. Additional regressions cover
revoked retries during restore, a second interrupted send, recovery by handle,
a held provider reply during unrelated work, immutable fixture versions, cadence
after ingress gaps, withdrawal checks and copied reports. The pinned release
rehearsal includes the full roster probe corpus. Follow-up review reproduced a
late write after takeover. H14 failed before the fix. The target now compares
the durable attempt under the same write lock as the journal and history update.

## Reproduction and limits

Run from the worktree root with the [locked tools](../quickstart.md) and full
Git history. The examples use a synthetic offline scope. The gate refuses
unapproved targets and cannot import a domain-supplied command. Keep the output
and job registry inside a disposable, trusted job directory.

```sh
set -eu
job=$(mktemp -d)
export HEADLESS_JOB_ROOT="$job"
fixtures=tests/headless_profile/fixtures/isolated
python3 scripts/check-headless-architecture.py --domain "$fixtures" \
  --declaration scripts/headless_profile/data/examples/durable.json \
  --target "$fixtures/flat.json" --seed 573 --output "$job/run"
python3 scripts/validate-headless-evidence.py --json \
  --scope "$job/run/scope.json" --report "$job/run/report.json"
python3 -m pytest tests/headless_profile -q --junitxml="$job/profile.xml"
python3 tests/headless_profile/test_profile_gate.py "$job/profile.xml"
```

A submitted report alone cannot grant conformance. Keep the four released checks
on their verified source. On a failed provisional rehearsal keep the old pin,
discard only the disposable install and retain outstanding work. A declaring
domain must fail its gate if any required check is unavailable. A return to four
requires the independent adoption record to permit it. No managed change,
adapter retirement, mandatory edition, hosted or real-data use is authorized.
