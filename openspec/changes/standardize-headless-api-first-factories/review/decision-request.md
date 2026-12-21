# DTN-027 decision request

**Draft for Brett Heap. Ratification is pending.** A successful validation run leaves task
1.4 open. Silence keeps implementation blocked.

## Decision requested

1. **Recommended. Ratify Option B for the opt-in profile and three pilot plans.** This
   authorizes planning the single upstream implementation feature. It preserves each
   domain’s decision on adoption, runtime, data and release. The provisional check can
   land outside the contract bundle only after both interpreters pass. An additive minor
   requires all three pilot reports, resolution and retest of affected findings, and its
   own release evidence. A mandate needs a later decision and a full warning minor before
   a breaking release.
2. **Return the packet for revision.** Identify the affected requirement or pilot and
   the evidence needed to reconsider. The released four-check baseline continues unchanged.

Record the decision separately with the owner, date, chosen scope, Git revision, SHA-256
of [the packet inventory](packet.sha256) and the referenced revisions below. Verify with
`sha256sum -c openspec/changes/standardize-headless-api-first-factories/review/packet.sha256`
at the repository root. Any input change requires a fresh inventory and review. No choice
is recorded here. A pilot plan confers no permission to change a managed deployment, use
real clinical data or release a domain.

Read the [proposal](../proposal.md), [alternatives](../design.md#options-considered),
[eight phases and reversal criteria](../design.md#phased-migration-plan),
[implementation handoff](../tasks.md) and
[DTN-027 register entry](../../../../docs/domain-neutralization-candidate-register.md#dtn-027-headless-api-first-domainxfactories)
together. The normative deltas govern the scope below.

## Review provenance

The source [revision request](revision-request-2026-12-20.md) is preserved byte for byte
from `opensoft/openXfactory-private`, branch `review/dtn-027-revision-request`, commit
`d110b10f95aee728ff549c21f8a0cad33bfc86bb`. Its parent draft
`fb4122ce02ec7d72e02ecd6af20abf0d13209bb5` matched the eight original draft documents
in this worktree. The local base for policy, active specifications and overlap review is
`opensoft/openXfactory` at `b45ffaf51f31ebca47997dcb699fd202cc10348c`.
The request records earlier choices and suggested wording. The corrections below resolve
conflicts in that wording, especially decisions 1, 5, 8, 10 and 12. The historical task
list and scenario count in the request are preserved for comparison.

## Six P1 corrections

| Review finding | Required behavior and discriminating evidence |
| --- | --- |
| 1. Replacement dispatch | [Execution](../specs/factory-headless-execution/spec.md) requires durable provider deduplication on the original identity or a provider fence followed by authoritative proof that no earlier attempt was accepted. A generation-only provider with an uncertain earlier send must suspend. |
| 2. Human decisions | [API](../specs/factory-api-first/spec.md) requires a separately authenticated, authorized human bound to the decision. A human-present channel cannot elevate a machine or delegate. A conforming client can carry the proof while every UI is offline. |
| 3. Pilot pin | [Conformance](../specs/domain-conformance-checks/spec.md) keeps the released four checks and verifies a second commit and artifact digests for the fifth blocking check. Exercise an older contract with and without a declaration. Consolidate only on upgrade to the additive bundle. |
| 4. Synthetic evidence | [Conformance](../specs/domain-conformance-checks/spec.md) requires an explicitly approved fixture-only scope. A synthetic pass cannot satisfy required operating evidence. medXfactory’s planned synthetic scope leaves hosted, managed and real-data claims unverified. |
| 5. Holds | [Conformance](../specs/domain-conformance-checks/spec.md) verifies the domain owner’s request, Brett Heap’s approval, scope, reason, exit condition and current review. Refuse the wrong approver, overdue 90-day review or missing reconsideration for any proposed required edition. |
| 6. Recovery after restore | [Execution](../specs/factory-headless-execution/spec.md) requires an independent bound on generations and a surviving operation inventory even when the caller never returns. Fence the old owner, reconcile by original reference and restore retry history. Incomplete evidence keeps affected work suspended. |

## Additional findings and disposition

- **Isolation and retention.** An unrelated provider stall cannot block independent work past
  its progress deadline. Clients persist keys before sending. Unsettled bindings survive
  timeouts, reload and retention boundaries. Expired keys must be distinguishable from new
  keys. A disposition records the responsible human and preserves uncertainty.
- **Reversal.** [Independent clients](../specs/factory-client-independence/spec.md) require
  a rehearsed deployment baseline or safe withdrawal for the first release. Cross-version
  evidence stays pending. A withdrawn predecessor requires a verified eligible alternative
  or the change stops. Gaps in usage evidence restart retirement observation.
- **Sequencing.** Provisional use, additive publication and possible enforcement have
  separate evidence and decisions. Closing the revision request in task 1.3 cannot satisfy
  task 1.4. The [runtime components](../specs/factory-runtime-components/spec.md) include
  the validator, tables, vectors, Node and Python interpreters, driver and starter. SDK
  generation remains deferred.

| Request references | Disposition in this packet |
| --- | --- |
| B1–B5, M12 | Human authority, independent active driver, takeover, explicit decision scope and alternatives. Phase 1 verifies the register. Each pilot supplies its own full inventory at entry. |
| M1–M4, N1–N4, N6–N8, N10, N12 | Canonical intent, subject and purpose, installation and layer scope, original reference, recoverable handles, route and authorization parity, terminal refusal, decision recording, intent-bound approvals, credential isolation and mapped outcomes. |
| M5–M11, N5, N9, N11, N13 | Meaningful version pairs, uncertain effects, schedules, replay and restore, two independent interpreters, a conditional fifth pack member, warning period, managed handoff and runtime authority mapping. |

The five deltas contain **15 requirements** (14 additions and one modification) and
**78 scenarios**. The original 27 plus 33 requested additions yield 60. The modified
requirement also carries forward four canonical scenarios. The panel corrections add 14.
The distribution is 17 API, 24 execution, 12 client independence, 6 components and
19 conformance. These are acceptance criteria for implementation.

## Evidence and remaining authority

The register pins source observations for codeXfactory, opsXfactory and medXfactory.
The codeXfactory local candidate `9b7b5a8be169ed75ab72a20b34f6ca47bf06a3a8` remains
held by review `f82ebefa64b5014298a33c7ea86011e3945c3259`. Phase 5 requires closure
of R1–R10, disposition of follow-ups and integrated requalification. Portfolio remains
the QA execution authority and creating-browser evidence remains separate. Phase 6
must establish independent report access and isolation on opsXfactory. Phase 7 keeps
medXfactory triggers proposal-only and requires separate authority for each decision.

At the local base, `neutral-job-envelope` supplies scope, `workflow-gate-contract` supplies
gate shape, `roles-authority-model` governs parked decisions and `credential-contracts`
governs grants. `deployment-handoff-boundary` controls managed changes. The existing
`domain-conformance-checks` pack, `factory-mcp-conformance`, the MCP auth-profile delta
and the [versioning policy](../../../../docs/contract-versioning-policy.md) retain their
respective obligations. The open credential escrow, tenant manifest and requirement
reference proposals confer no new authority here.

Validation can establish packet integrity and repository compatibility. The upstream
feature must still prove the two interpreters, live driver, negative controls and starter.
Each pilot must prove the applicable provider guarantees, storage recovery, revocation,
independent routing, rollback and retirement in its approved environment.
