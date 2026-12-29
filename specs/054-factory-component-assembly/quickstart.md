# Local verification

From the parent checkout with its locked Python dependencies and Node.js 22 installed, run

```sh
git submodule update --init --recursive -- components
python3 -B scripts/verify-factory-components.py
python3 -B -m pytest -q tests/component_assembly tests/doc-health/test_pin_shape_adapter.py \
  tests/doc-health/test_tag_hygiene_pinned_targets.py
python3 -B -m pytest -q tests/component_assembly/foundry_parity.py
python3 -B -m pytest -q tests/component_assembly/muscle_parity.py
python3 -B -m pytest -q tests/component_assembly/mesh_parity.py
python3 -B -m pytest -q tests/component_assembly/mind_parity.py
python3 -B scripts/validate-manifest-digests.py
```

Run all four parity suites after the graph check. The first requires the
Foundry selected by [xMuscle](../../components/openXmuscle)
and checks the selected Python and Node readers against the original
factory fixtures. Both readers must reproduce 144 observations across 40 families and 90 variants.
To install or use the offline evaluator without the reference stack, follow
the [standalone guide](https://github.com/opensoft/openXfoundry#offline-managed-attempts).
No operational access or domain contract upgrade is required.

The second verifies the selected xMuscle worker table and all 43 examples
against the factory CLI and its independent Node interpreter. It compares the
independent duplicate submission with the managed transfer and checks
that revoking delivery prevents work. For offline use without openXfactory,
follow the [xMuscle guide](https://github.com/opensoft/openXmuscle#run-a-worker-simulation).

The third compares the selected xMesh bindings, public examples and
parked delivery with the reference. It checks all nine outcomes on
each of 20 addresses, then passes evidence from an offline worker
through xMesh. Only the permitted status reaches the recipient.
A retry must not return old evidence or contact the receiver again.
For independent use, see the [xMesh guide](https://github.com/opensoft/openXmesh#local-routing).

The fourth reproduces 16 public review rosters and their conditions
from the observed facts. It checks 35 xMind tracking examples against
the public Python adapter and the independent Node reader. An offline Foundry result reaches xMind
through xMuscle and xMesh. A completion notice alone must still prompt
reconciliation until the host verifies the result and confirms cleanup.
For independent use, see the [xMind guide](https://github.com/opensoft/openXmind#plan-a-review).

## Run the selected implementations

After initialization the public commands use local files. They do not
fetch code or search adjacent checkouts. Keep Git available and leave the
selected code legs clean. After changing revisions, synchronize them with
the submodule command above and start a new process.

| Parent command | Selected implementation | Responsibility retained here |
| --- | --- | --- |
| `scripts/validate-omnigate-rings.py --all --compare` | xMuscle's Foundry | Command and attested conformance inputs |
| `scripts/headless_profile/evaluate.py` | xMuscle for worker, xMind for tracking | Edition 1 JSON and exit codes, independent Node reader |
| `scripts/check-headless-architecture.py` | xMuscle observer and xMesh profile bindings | Job lifecycle, isolated sockets, policy, approvals and receipts |
| `scripts/validate-headless-profile.py` | xMesh discovery, mappings, documents and disclosure | Factory schemas, authentication and human decisions |
| `scripts/validate-council-convening.py` | xMind predicates and roster | Registry, evidence, protocol checks, admission and live head |

Run scripts with Python 3. To install just one offline interpreter, choose
`tracking` or `worker`. The command creates `offline-tracker` or
`offline-worker` in the current directory and refuses an existing target.
For example, run

```sh
python3 -B scripts/headless_profile/evaluate.py --export tracking
```

Copy the resulting `evaluate.py` and `data/tracking.json` together.
The exported command reads the same JSON request on standard input and
needs only Python. The repository adapter depends on the selected code
legs and must stay in the checkout.

The original headless pilot approval still identifies only its original
56 files. A new pilot requires a separate reviewed commit and manifest
covering the loader, selected source files and tables. Existing domain
contract references, release tags and operational approvals do not move.

## Restore and upgrade

To undo the consumer switch, revert its complete merge through review and
run the previous tree's tests. The same four assembly selections support
both revisions. Keep using the original pinned pilot for approved jobs.

For an upgrade, review the child assembly first. Change its gitlink and
complete selection pin together. Repeat the checks in a clean checkout.
Revert the entire adoption commit and synchronize submodules for a file-only
rollback. When reverting the first admission, verify that its mount and
pin disappear from the tracked tree and use the previous revision's checks.
Do not rewrite tags or discard local changes.
