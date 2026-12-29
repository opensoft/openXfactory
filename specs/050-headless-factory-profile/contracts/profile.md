# Proposed component and check interfaces

Status: draft
Kind: planning contract

All commands and paths in this document describe future implementation. They create no
runtime service. Names of neutral result classes are local to the verifier. A domain
publishes a total mapping from its existing codes without changing those codes.

## Profile and installer

Use closed versioned JSON documents under `scripts/headless_profile/data/` with
`schema_version` and `kind`. Reject duplicate keys, unrecognized fields, unsupported
versions, undeclared references, invalid bounds and inconsistent mappings. Allow extensions
only through named, versioned domain schemas. The [logical model](../data-model.md) defines
required semantics. Validate scope and refusal examples alongside success examples.

- A declaration identifies the reviewed inventory, approved environments, contract release
  commit, tag and digests, operating scope, overlays, withdrawal source, service bindings,
  client surfaces, schedules and a six-part compatibility matrix. In a pilot it additionally
  selects an independently approved upstream commit and the digest of its file manifest.
  Keep the pilot declaration separate from the released stack pin.
- Map discovery, scoped listing, eligibility, commands, operation listing and status, evidence,
  approvals, revocations and recorded decisions to serving authorities. A Hermes mapping is
  permitted where the owner has selected it. Preserve job, credential, gate and handoff
  contracts. For HTTP supply OpenAPI, versions, operation IDs, typed inputs and examples.
  A read-only surface declares its limits and refuses mutations.
- Resolve dependencies from trusted pins. Verify every file before execution using bytes
  at that commit, declared compatibility and independent withdrawal status. The manifest
  covers tables, interpreters, vectors, schemas, driver, provider double, validator, starter
  and their executable dependencies. Reject missing, duplicate, unlisted, escaping or
  substituted paths. The enclosing approval binds the manifest digest and source commit,
  avoiding self-reference. Rebuild twice and compare the payloads byte for byte.
- On an opt-in release an undeclared domain retains its four checks. A declaration runs
  them plus the profile check. Before bundling load the fifth from the verified pilot source.
  After upgrading to the bundle use its one verified checkout and refuse a lingering override.
  Resolve eligibility from independent adoption records, so removing a required declaration
  fails. Never silently fall back to four on a verification error.

## Offline decisions

Both interpreters consume one UTF-8 JSON request on standard input and emit one JSON decision
on standard output. Inputs name a table, edition, immutable table digest, observed state and
policy. Use finite enums, bounded integer times and explicit presence markers. Compare
canonicalized objects by field value. No shared evaluator, domain import, I/O with a provider,
clock read or hidden retry is permitted. Time and observation facts are supplied as inputs.

| Table | Inputs | Permitted outputs |
| --- | --- | --- |
| Tracking | Authorized observation, key state, remaining budget, elapsed time, attempt and delay bounds, cleanup status | Poll with bounded delay, retry the same binding, reconcile, stop or refuse. Exhaustion stops automatic attempts and preserves reconciliation. |
| Recovery | Durable attempt, current grant and writer, generation, previous send possibility, provider capabilities, ordered readback, proof completeness | Stop stale work, reconcile accepted work, authorize a safe send, suspend, request disposition or verify a result. A decision never executes an effect. |

For each table reject invalid values, overlapping or missing matches and out-of-range delays.
A well-formed refusal is an expected decision. A malformed request is an invalid invocation.
Every vector names its input, expected class, reason and invariant side effects. Test each
interpreter against expectations before comparing them to one another.

| Observation at takeover | Permitted action |
| --- | --- |
| Ownership or current permission absent | No send, even if policy evaluation started under a valid lease. |
| Acceptance known | Reconcile the accepted effect by the original reference. |
| Prior acceptance uncertain, durable deduplication covers every attempt through the retry horizon | Retry with the original provider identity only, under renewed authority. |
| No covering deduplication, earlier generations fenced, subsequent authoritative observation rules out every earlier acceptance and in-flight request | Current owner may send once under the same identity. |
| Generation check alone, stale miss, incomplete fence, expired assurance, unbounded restore or contradictory facts | Suspend. Human disposition cannot manufacture verified completion. |

Deduplication never overrides a confirmed success, a revoked grant or incomplete restore.
At a provider fence test two fresh fixtures. Release the earlier request just before the
fence in one and just after it in the other. Compare both submissions and committed effects.

## Command boundary

| Planned invocation | Obligation |
| --- | --- |
| `python3 scripts/validate-headless-profile.py --declaration FILE --inventory FILE --json` | Offline structural and semantic verification. Reject unmapped shipped calls, weakened overlays and missing prerequisites. This verdict alone grants no operational conformance. |
| `python3 -m scripts.headless_profile.evaluate` and `node scripts/headless_profile/evaluate.mjs` | Read the same request format and table bytes. Emit a decision with reason and table identity. Keep implementation sources independent. |
| `python3 scripts/check-headless-architecture.py --domain DIR --declaration FILE --target FILE --output DIR` | Run the verified driver on an isolated domain target from the declared lane. Verify observations and produce a redacted run report. |
| `python3 scripts/validate-headless-evidence.py --scope FILE --report FILE --json` | Verify prior approvals, independent pins, case identities, run controls and the decision for each requested scope. A standalone report read never replaces the driver run. |

Exit 0 requires a complete successful check or a well-formed decision. Exit 1 denotes
contract or behavioral findings. Exit 2 denotes an invalid invocation, missing dependency
or blocked evidence. Both nonzero exits block the calling gate. Diagnostics identify the
case, class and redacted reason. Never accept credentials in command arguments.
