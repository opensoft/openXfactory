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
and checks the synthetic inputs, expectations and both pairs of readers.
All four must reproduce 144 observations across 40 families and 90 variants.
To install or use the offline evaluator without the reference stack, follow
the [standalone guide](https://github.com/opensoft/openXfoundry#offline-managed-attempts).
No operational access or domain contract upgrade is required.

The second verifies the selected xMuscle worker table and all 43 examples
against the reference Python and Node interpreters. It compares the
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
the Python and Node readers. An offline Foundry result reaches xMind
through xMuscle and xMesh. A completion notice alone must still prompt
reconciliation until the host verifies the result and confirms cleanup.
For independent use, see the [xMind guide](https://github.com/opensoft/openXmind#plan-a-review).

For an upgrade, review the child assembly first. Change its gitlink and
complete selection pin together. Repeat the checks in a clean checkout.
Revert the entire adoption commit and synchronize submodules for a file-only
rollback. When reverting the first admission, verify that its mount and
pin disappear from the tracked tree and use the previous revision's checks.
Do not rewrite tags or discard local changes.
