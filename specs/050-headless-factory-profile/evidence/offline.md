# T023 offline headless profile

Status: record
Kind: verification
Recorded: 2026-12-21 UTC

## Result and boundary

The [feature](../spec.md) passed the offline milestone at source revision
`2ae9e60b781b8596101a45bf93161d4fb57fbc40`. The provisional 1.0.0 fixture contract uses
edition 1. This revision identifies the inputs for reproduction. A separate
trusted approval must bind any later pilot installation to its commit and file
manifest. No component was added to the released contract bundle.

The process and its children ran without network access. A private Linux
seccomp filter denied socket creation, connections, binding, listening,
acceptance and io_uring setup. A Python socket and a Node loopback connection
both received EPERM. The verifier used Python 3.12.3 and Node 22.24.0, synthetic
identities, local files and standard input. The second seed was generated in
a clean environment with an empty home. No UI, domain package, provider,
service process or credential was required.

Each implementation matched all 35 tracking and 43 recovery vectors. This includes
68 well-formed decisions and ten malformed requests per language. Each also
matched 80 generated inputs per seed. The rows below record SHA-256 over a
compact JSON object with sorted keys mapping case IDs to decisions, with null only
for confirmed invalid invocations. Both languages produced each digest.

| Inputs | Decisions per language including invalid inputs | SHA-256 |
| --- | ---: | --- |
| Regression seed 5073 | 158 | `d866720b0c54d360758f237b1858c7fa973937340652ad4223eae11b22d63956` |
| Fresh seed 755894362 | 158 | `d1479e002662843f7d3c267ffe451c59991aca32f65d963cf9cf34c088cefd99` |
| Lost-response trace, original binding and 11 decisions | 11 | `b8182f010e8f20fdc4b693168f1e25a5b05e641986217d45fde2327247ea7059` |

The complete offline feature suite returned **227 unique passes, zero failures,
zero errors and zero skips**. The JUnit check compared every primary scenario
node to the [case index](../../../scripts/headless_profile/data/cases.json) and
required exactly 78 vector results for each interpreter.

The 78 decision inputs and the [78 OpenSpec scenarios](../traceability.md)
are different sets. This slice owns the 23 primary scenario nodes A01–A17 and
R01–R06. Domain behavior and the active driver remain unverified.

## Admission and recovery

The synthetic journal saved one scoped key before sending. A replacement
client reloaded that key through a target alias and recovered the original
operation, correlation and provider reference from one binding. Changing the
purpose conflicted. The returning stale writer stopped. A known acceptance
required reconciliation, an incomplete in-flight fence suspended work and
missing cleanup prevented verification. The independent projection exposed
only the receipt field and returned nothing after revocation. The pre-dispatch
sink failure stopped the send.

These are pure decisions with zero external effects. The journal and provider
observations were supplied by the fixture. Phase 4 must independently count
submissions and effects and exercise live disconnect, takeover and reversal on
an isolated target. This record grants no hosted, managed, clinical, pilot or
release acceptance.

## Build and controls

| File or payload | SHA-256 |
| --- | --- |
| Two byte-identical builds of the 30-member offline manifest | `9f8c5755e37d31151c3559337054700bf16f5d539d10e55b09d1c29c590c9343` |
| tracking.json | `8929a59515e1d384aa9c05cbaddabd79831f666e919732b38d4c68a9b3b3826b` |
| tracking-vectors.json | `b09fe8e637bb2ba57b2dff10dd6ce9810205d5cb7d04d4f0542d88f2f893d881` |
| worker.json | `add89392cba7d59326e868578087d76a291414a9506b52478dd475b7a6e4aa0a` |
| worker-vectors.json | `614bea6b5eefb7dd6590cfefa53c53b13d3de084aa6c284ea6350d3da68db646` |

An independent read from Git at the source revision matched all 30 member
paths and all 30 file digests. The source revision contains the implementation
through T022. The T023 record and acceptance test follow in a separate commit
and are outside the payload.

The [manifest builder](../../../scripts/headless_profile/package.py) fixes the
paths and hashes every member. Use the trusted verifier with an independently
supplied withdrawal set. Missing, surplus, linked, substituted, incompatible
and withdrawn members blocked verification. The outer digest and revision are
excluded from the payload. The full driver package requires a new build at T042.

Negative controls also rejected skipped cases, duplicate or changed vectors,
an absent interpreter, a changed table, a result differing only on the generated
in-flight case, unknown outcomes and a weaker overlay. The durable example
exercised eight authority cases on each of 13 paths. Its static command checks
consistency with the supplied inventory. Independent owner and release records
and observed runtime decisions remain prerequisites for conformance.

## Reproduce

From the repository root use the [locked tools](../quickstart.md), full Git
history and the pinned OpenSpec CLI. The decision commands need only local
tables and their respective interpreters. Run in an offline process or container.

```sh
set -eu
export OPENSPEC_TELEMETRY=0 PYTHONDONTWRITEBYTECODE=1
d=scripts/headless_profile
for mode in read-only durable; do
  python3 scripts/validate-headless-profile.py --json \
    --declaration "$d/data/examples/$mode.json" \
    --inventory "$d/data/examples/$mode-inventory.json"
done
python3 -m pytest -q -p no:cacheprovider tests/headless_profile
python3 -m scripts.headless_profile.equivalence
python3 - <<'PY'
from scripts.headless_profile import equivalence as eq, package
a, b = package.build("."), package.build(".")
assert a == b
print(package.digest(a))
for seed in (5073, 755894362):
    cases = eq.schedule(seed)
    print(eq.compare(seed, cases, eq.exercise(cases)))
PY
```

Each request carries `table`, `edition`, `digest` of the exact table bytes,
`state` and `policy`. Use the complete request from `eq.schedule(5073)["worker-before-fence"][0]`
as an example. Both commands in the [profile contract](../contracts/profile.md)
consume a single JSON document on stdin. A standalone installation needs only
`evaluate.py` or `evaluate.mjs` and the corresponding `data/<table>.json`.
All observation inputs must come from the consuming domain's authenticated
sources. A caller cannot grant itself authority by sending these fields to a service.

Table predicates use two exclusive edges in the order true, false. Evaluation
starts at `access`. Each row holds a field, operator, operand and both targets.
`$` names a field operand. The `fits` operator checks delay plus elapsed time
against the budget. All time quantities in a request share a unit. A terminal
edge names a decision and reason. A send decision preserves the original identity.
`resolve` records human disposition and remains distinct from `verify`.
Any change to inputs requires another comparison and fresh evidence.
