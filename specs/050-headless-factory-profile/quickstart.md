# Verify feature 050

Status: draft
Kind: planning runbook

## Available now

From the feature worktree root, select the feature explicitly. Use the pinned OpenSpec
1.12.0 CLI and the repository’s locked Python environment.

```sh
set -eu
export SPECIFY_FEATURE=050-headless-factory-profile
export SPECIFY_FEATURE_DIRECTORY=specs/$SPECIFY_FEATURE
export OPENSPEC_TELEMETRY=0
change=standardize-headless-api-first-factories
bash .specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks
python3 scripts/proposal-support.py . verify "$change"
python3 scripts/validate-openspec-cli-pin.py --change "$change"
python3 scripts/validate-sequenced-after.py . --ledger-diff
git diff --check
```

The [owner record](../../openspec/changes/standardize-headless-api-first-factories/review/ratification.md)
contains the verification command for the historic inventory. It reads the approved Git
objects. The following read-only check verifies the working deltas and planned task links.
It cannot certify runtime behavior.

```sh
python3 - <<'PY'
from pathlib import Path
import json, re, subprocess
root = Path("specs/050-headless-factory-profile")
name = "standardize-headless-api-first-factories"
base = Path("openspec/changes") / name / "specs"
report = json.loads(subprocess.check_output(["openspec","show",name,"--json","--deltas-only"]))
groups = {"A":"factory-api-first","H":"factory-headless-execution","C":"factory-client-independence",
          "R":"factory-runtime-components","K":"domain-conformance-checks"}
tasks = (root / "tasks.md").read_text()
matrix = (root / "traceability.md").read_text()
ids = re.findall(r"^- \[[ xX]\] (T\d{3}) ", tasks, re.M)
assert ids == [f"T{i:03d}" for i in range(1, len(ids)+1)]
assert len(re.findall(r"^## Phase [1-8] ", tasks, re.M)) == 8
rows = [s.split("|") for s in matrix.splitlines() if re.match(r"^\| [AHCRK]\d\d \|",s)]
index = {s[1].strip(): s for s in rows}
assert len(index) == len(rows) == 78
counter = 0
for key, capability in groups.items():
    source = (base / capability / "spec.md").read_text()
    parsed = [d["requirement"]["scenarios"] for d in report["deltas"] if d["spec"] == capability]
    blocks = source.split("### Requirement: ")[1:]
    assert len(blocks) == len(parsed)
    number = 0
    for block, scenarios in zip(blocks,parsed):
        counter += 1
        parts = block.split("#### Scenario: ")[1:]
        assert len(parts) == len(scenarios) > 0
        for raw, scenario in zip(parts,scenarios):
            number += 1
            title, body = raw.split("\n",1)
            assert scenario["rawText"].strip() == body.split("\n## ")[0].strip()
            row = index[f"{key}{number:02d}"]
            assert title in row[2] and f"FR-{counter:03d}" in row[3]
            linked = re.findall(r"T\d{3}",row[4])
            assert linked and set(linked) <= set(ids)
assert counter == len(report["deltas"]) == 15
for prefix,total in [("FR",20),("SC",8)]:
    for i in range(1,total+1):
        identity = f"{prefix}-{i:03d}"
        assert identity in (root/"spec.md").read_text() and identity in tasks
print(f"{counter} requirements, {len(rows)} scenarios, {len(ids)} tasks, 8 phases")
PY
```

## Once the named tasks have been implemented

These commands express future acceptance. Missing executables or fixtures are blockers.

1. Run `python3 -m pytest tests/headless_profile -q`. Require both interpreters, full
   case identity comparison and zero skipped mandatory cases. With no UI, use neutral
   identities and aliases. Discover an allowed operation, submit once, drop the reply,
   restart the worker and read the original receipt from an independent session.
2. Run the commands in [the profile contract](contracts/profile.md) on the approved
   fixture. Vary the reader’s grant before the second read. Require denial after
   revocation. Interrupt an earlier send on either side of the fence. Require one
   effect or suspension with no unsafe retry. A lost sink before dispatch yields none.
3. Repeat with a replayed observation, duplicate-effect variant and missing case.
   Each must fail for the intended reason. Repeat a seed with a fresh challenge.
   Verify control evidence and job cleanup even on interruption.
4. Test the old release, provisional and bundled declarations with a second starter
   run. Exercise eligible and withdrawn prior components, unreadable queue formats,
   uncertain restore, an adapter with an unknown caller and interrupted observation.
5. Inspect [each pilot’s evidence requirements](contracts/conformance.md). Submit
   synthetic negative and positive records to test the reader, then separately await
   reviewed owner evidence. Never send a fault schedule to a managed target.
6. After all three reports, validate the release candidate using the
   [release policy](../../docs/contract-versioning-policy.md). Use the existing
   `validate-contract-release.py` build, verify-commit, verify-promotion and verify-tag
   operations at their separate stages. Refuse a changed digest, missing approval or
   stale evidence. Preserve the prior eligible pin on failure.

Run the repository gates against each actual implementation head. Require a clean
checkout, pinned dependencies, approved source proofs, exact JUnit counts and named
checks. Run the PostgreSQL gate in an isolated job as it regenerates evidence.
A missing dependency never turns a required check into an optional check.
