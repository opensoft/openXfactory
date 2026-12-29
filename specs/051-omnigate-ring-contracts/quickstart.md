# Verify feature 051

Status: draft
Kind: guide
Date: 2026-12-23

## Check the planning packet now

Use the feature worktree root with the project's Python environment, Git
history and pinned OpenSpec CLI available. These checks need no device or
tenant access.

```sh
set -eu
export SPECIFY_FEATURE_DIRECTORY="$PWD/specs/051-omnigate-ring-contracts"
export OPENSPEC_TELEMETRY=0
bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
python3 -B scripts/proposal-support.py . verify add-omnigate-rings
python3 -B scripts/validate-openspec-cli-pin.py --repo . --change add-omnigate-rings --strict
python3 -B scripts/validate-sequenced-after.py . --ledger-diff
git diff --check
```

Expect feature 051 and its plan, tasks and supporting documents, a verified
proposal origin, a valid change and no ledger drift. Verify the eight original
files using the [owner decision](../../openspec/changes/add-omnigate-rings/review/ratification.md#approved-inputs).
Check proposed behavior against the [scenario map](traceability.md).
Complete Spec Kit analysis and resolve critical findings before coding.

## Run the offline candidate

Use Python 3.12 with the [locked CI dependencies](../../requirements/hermes-runtime-contracts.lock)
and Node.js 22. Compare the results with the [qualification record](evidence/qualification.md).

```sh
set -eu
python3 -B scripts/validate-identity-brokering.py --strict
python3 -B scripts/validate-worker-enrollment.py --strict
python3 -B -m pytest -q tests/omnigate_rings
python3 -B scripts/validate-omnigate-rings.py --case C05 --compare
python3 -B scripts/validate-omnigate-rings.py --all --compare
python3 -B scripts/validate-openspec-cli-pin.py --repo . --all --strict
```

C05 must report one winner for either ordering, a single charge on retry
and no reuse of uncertain capacity. The full report must cover all 40 families
and show zero differences. Check exit codes and failure controls against the
[conformance interface](contracts/conformance.md). Confirm an unauthorized
scope sees neither another ring's data nor its prior decisions.

If a reader disagrees, retain the first differing case, step and field. Check
the controlling OpenSpec scenario before correcting the input, expectation or
reader. Rerun the case and the full comparison. Hold publication on any
unresolved difference. No step here installs software on a contributor device,
publishes a contract or enables a ring.
