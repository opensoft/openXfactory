# Information model and state transitions

Status: draft
Kind: implementation design

These logical records describe observable obligations. A domain retains its own schema,
transactions and storage. References below are opaque and scoped. A neutral artifact never
contains an application database, raw credentials, clinical content or provider payloads.

| Record | Identity and relationships | Validation |
| --- | --- | --- |
| Profile declaration | Domain, edition, approved scope, release identity, optional pilot identity, overlay, caller inventory and artifact references | Resolve an independent approval before loading code. Reject unrecognized editions, weakened rules, conflicting pins, withdrawal or missing evidence. |
| Operation binding | Stable operation and version, role, serving service, audience, target type, bounds, preconditions, retry policy, outcomes, paths and adapter aliases | Map every shipped route and every supported action. A missing source is unavailable. A read-only role cannot acquire write authority. |
| Actor and decision | Client grant, principal type, human or delegated proof, installation, stack, layer, tenant, subject, purpose, target, intent and policy revisions, approval reference and audit event | Recheck every applicable dimension before use or disclosure. Apply least privilege across them. Never infer authority from a body field or cached eligibility. |
| Admission | Unique scoped key, canonical target, intent fingerprint, operation handle, correlation, immutable provider reference, obligation, timestamps, status and expiry evidence | Reserve once after alias normalization. Persist the handle and obligation atomically. Distinguish an authorized replay from conflict, busy, expired and unknown freshness. |
| Schedule and claim | Accountable owner, dedicated grant, due occurrence, missed-run policy, progress bound, current writer, increasing generation, checkpoint and attempt sequence | One due key per scope and schedule occurrence. Check current owner after asynchronous work. A stale owner cannot commit. |
| Attempt and recovery | Admission, generation, send marker, provider guarantee, fence receipt, lookup result, original reference, optional attached provider receipt and disposition | Checkpoint before sending. Count submissions separately from accepted effects. Keep an independent generation ceiling and a complete post-snapshot attempt inventory. |
| Evidence and completion | Operation identity, permitted projection, result verification, cleanup obligations and proof references | Completion requires current access and verified result plus required cleanup. A permitted reader can recover by scoped list and target. |
| Compatibility and retirement | Immutable tuple, predecessor and withdrawal records, supported directions, pending-work proof, ingress counters, cadence, owner confirmations, restoration evidence | Resolve all six identities. Missing intervals restart the window. An unknown caller or unresolved rollback blocks retirement. |
| Run and pilot report | Approved scope, revision set, seed, fresh challenge reference, expected and observed cases, asserts, effects, redacted evidence, reversals and outcome | One receipt per case and combination. Link reviewed dependencies. A report may contain several environment-specific verdicts. |
| Hold and release dossier | Domain request, reason, obligations, approver, dates, exit criteria, pilot report identities, affected retests, release evidence and edition decision | Require Brett Heap’s attributable approval and review within 90 days and at every proposed required edition. An active hold is never adoption. |

## Admission and replay

A key is scoped by tenant, effective principal, operation and resolved target. Map that scope
to the existing installation, stack and layer. The immutable intent also includes subject,
purpose, protected revision, selection and normalized effect-bearing input. Resolve aliases
and authenticate before lookup. A caller persists the scoped key before sending. A transport
request ID can change without changing the logical key.

1. Validate current access. On denial record a redacted refusal if the sink is available.
   A missing pre-effect decision sink disables the affected operation. A definitive refusal
   is terminal for that submission. A fresh grant requires a new submission.
2. Compare a matching key only inside its authorized scope. Equivalent intent returns the
   original handle. Changed intent conflicts. Lease contention cannot allocate a second
   handle. Refuse unverifiable freshness. Return expired for a known expired key.
3. Preserve unresolved bindings until all obligations settle. Only then start the terminal
   replay window. Maintain an expiry record or verifiable lifetime beyond the window.

## Worker transitions

| Prior state and observation | Required transition |
| --- | --- |
| Admitted and current | Claim, checkpoint the attempt and recheck authority, generation and decision recording at the effect boundary. |
| Claim or authority lost before a proven unsent attempt | Stop the stale worker. Reevaluate only through the current owner. A definitive refusal stays terminal. |
| Attempt may have reached the provider, including a recording failure after send | Suspend further sends and reconcile using the same provider reference. Preserve late replies for the current owner. |
| Earlier acceptance verified | Recover the original result, markers and cleanup. Never resend an accepted effect. |
| Outcome unknown | Follow the retry rules in the [component contract](contracts/profile.md). Without proof, suspend for an authorized human decision. |
| Evidence and required cleanup verified | Settle as verified completion. A disposition instead records `resolved by disposition`, retaining the uncertainty and responsible human. |
| Restored snapshot | Freeze affected commands, scheduling and sends. Establish the independent ceiling and complete missing-operation set, fence above the ceiling, reconcile each gap and rebuild replay and expiry records before reopening. |

Readiness is per scope. A successful scan clears exactly the stale failures now resolved by
peers. An unrelated stall cannot prevent progress before a declared deadline. A shared
dependency failure affects every scope relying on it.
