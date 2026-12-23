# Offline conformance interface

Status: draft
Kind: contract design
Date: 2026-12-23

## Case inventory

Use the IDs and accountable owners in the [scenario map](../traceability.md).
Assign one family to each of the 36 scenarios and X01 through X04. A family
can contain several variants. Give every source requirement a permitted path
and a refusal or constraint. Pair variants by changing one relevant fact where
possible. Preserve all unaffected device, ring and attempt records for comparison.

| File under `scripts/omnigate_rings/data/cases/` | Required content |
| --- | --- |
| `index.json` | Case ID, variant, requirement, story, owner, evidence type, input and expectation paths and digests. Refuse missing, duplicate, extra or untraceable cases. |
| `<id>/<variant>.input.json` | Fixed UTC clock, zone offsets at transitions, initial records, ordered events, authenticated actors and synthetic proof references. Include an explicit ordering of simultaneous events. |
| `<id>/<variant>.expected.json` | Reviewed per-step outcome, reason, authorized effects, revisions, grants, bytes released, accepted results, both counter sets, pending cleanup and permitted report projection. |

Each file carries `kind` and `schema_version`. Validate the inventory and
schemas locally. Confine paths to the package. Never resolve external references.
Feed only inputs and contract definitions to each evaluator. The comparator
alone reads expectations. Review fixture changes against the governing text
before accepting new digests. No automatic update of expected outcomes.

## Required probes

| Family | Fixed observation | Single change and expected consequence |
| --- | --- | --- |
| P01–P08, I01–I04 | Verify a personal account, then authorize setup only. Zero implicit jobs or ring selections. Managed enrollment preserves its existing checks. | Keep verification incomplete, block the route, change the signer or withdraw at reboot. No progress past the failed check. |
| R01–R05 | Two instances with identical display names receive distinct private IDs. Repeat the first provisioning request. Reuse its ID. Allow open and moderated joins under their own terms. | Redeem an invitation for another person, ring or generation. No membership. |
| R06–R13 | Select different subsets of two private rings and three communities on two devices. Accept a verified attempt in its original scope only. | Change the tenant, origin, isolation, terms, release or destination. Reject at the first affected boundary. No new disclosure after failure. |
| C01–C04 | Reproduce the single private offer, [four-way split](../spec.md) and 60% plus 25% partial offer. Leave 15% unassigned. | Add a paused share that takes the sum to 101%. Preserve the entire previous revision. |
| C05–C07 | With two slots used out of three, replay both orders of two otherwise eligible contenders. Exactly one wins in each order. | Drop the winner's reply, retry, then time out while retaining 4,096 bytes. No duplicate charge. Release retained bytes only on verified cleanup. |
| C08–C10, P09 | Pause one ring, lower a busy ceiling or revoke while disconnected. Show the effective restriction and outstanding acknowledgement separately. | Reboot or reconnect with the old revision. No stale grant, late result or premature cleanup claim. |
| X01, X02 | Keep v1 behavior unchanged. An authorized replay returns the same receipt with no effect. | Reject an unsupported version, changed payload or foreign caller. Reveal no past receipt to an unauthorized actor. |
| X03, X04 | With 1,003 millicores, 3,333 basis points and quantum 10, the ceiling is 330 millicores. Only the owner sees the device total. | Increase requested CPU from 330 to 331 including overhead or ask for another steward's report. No additional capacity or disclosure. |

## Reader and comparator protocol

The planned Python CLI loads all families with `--all` or one with
`--case C05`. The independent Node reader consumes one input per invocation
on standard input. Both emit a versioned report with a case ID, variant
and ordered steps. Use the [decision interface](decisions.md) and [model](../data-model.md).
Preserve event order and sort unordered record sets by scoped ID. Compare
integers exactly, including zero and retained charges. Missing fields and
extra effects fail comparison. Run both consumers with consistent fixed
time inputs and no shared evaluator code or access to each other's reports.

The Python CLI option `--compare` requires both readers and the expected
report to agree at every step. Emit a sanitized difference naming the case,
step, field and reason. Exit 0 for complete agreement, including expected
denials. Exit 1 for a decision, coverage or accounting mismatch. Exit 2 for
invalid invocation, unreadable inventory, missing consumer or broken harness.
A malformed request inside a valid negative case is an expected decision.
An unreadable case file is a harness error.

## Evidence boundary

Record reviewed input digests, source revision, reader versions, case counts,
failures, owner and disposition. Reject a deliberately incorrect total,
extra successful transfer and missing case to demonstrate sensitivity. Persist
only synthetic IDs and bounded diagnostics. A passing report establishes
contract agreement. Separate records must establish broker compatibility,
contract publication, each factory's pinned adoption and physical pilot results.
