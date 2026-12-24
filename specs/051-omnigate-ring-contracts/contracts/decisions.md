# Decision interface for Omnigate Rings

Status: draft
Kind: contract design
Date: 2026-12-23

## Common request and response

A transport supplies authenticated context separately from the request.
The evaluator receives the [records](../data-model.md), a fixed evaluation
instant, current authority and one operation. The following example uses
synthetic IDs from the P04 permit case. Its device, ring, profile and attempt coordinates identify the request context. Only installation is in scope here. An approval to prepare a computer grants no work.

```json
{
  "expected_revision": 1,
  "kind": "request",
  "operation": "approve_install",
  "operation_id": "op-1",
  "payload": {
    "consent": {
      "config": "ubuntu",
      "expires": "2026-01-01T13:00:00Z",
      "installation": "pc1",
      "kind": "consent",
      "owner": "owner",
      "purpose": "install",
      "release": "v2",
      "reporting": "usage",
      "schema_version": "candidate.1",
      "start": "2026-01-01T12:00:00Z"
    }
  },
  "schema_version": "candidate.1",
  "scope": {
    "attempt": "j1",
    "device": "pc1",
    "profile": "linux",
    "ring": "a"
  }
}
```

```json
{
  "effects": [
    "install_approved"
  ],
  "kind": "decision",
  "operation_id": "op-1",
  "outcome": "allow",
  "reason": "install_approved",
  "revision": 2,
  "schema_version": "candidate.1",
  "work_grants": 0
}
```

All responses contain these decision fields. Scope-specific results accompany
the decision as filtered records. Only authorized callers see the current
revision. Use null when disclosure is forbidden. Outcomes are `allow`, `deny`,
`wait` and `conflict`. Every operation declares its allowed effects and reasons.
Only a positive decision can start work or release data. Refusals can record
audit evidence and protective restrictions. They cannot enlarge a grant.

1. Reject malformed requests and unsupported kinds or versions. Authenticate
   the caller, authorize the operation and check permitted visibility before
   looking up an earlier response. Only public discovery permits anonymous use.
2. Bind each mutation ID to the actor, operation, scope and canonical payload
   including the expected revision. Use a deterministic, key-sorted encoding of
   the closed ASCII field names and integer values. Preserve array order.
   Compare authenticated values independently of caller-supplied labels.
3. A matching retry returns the original receipt to the still-authorized caller
   without repeating effects. A changed binding gives `request_conflict`.
   An unauthorized requester receives `forbidden` without disclosing a prior
   outcome. A receipt cannot satisfy a current authorization check.
4. Check the expected revision for fresh writes. On `stale_revision` leave
   the whole record intact and return the current view if authorized.
   Commit the mutation, counters and receipt together. A new attempt requires
   a new identity and complete evaluation.

## Operation groups

| Operation | Who may act | Required result or first failure |
| --- | --- | --- |
| `discover`, `verify`, `link` | Public reader or claimant proving control | Expose only published community summaries. Verification and linking need independent proof. Refuse `unverified`. |
| `choose_route`, `approve_install`, `prepare`, `resume_setup` | Verified person, actual owner and authorized installer in their own steps | Check eligibility, managed policy, package, owner scope and checkpoint. Report `route_blocked`, `release_unverified`, `owner_pending` or `consent_expired`. |
| `provision`, `invite`, `admit`, `suspend` | Owning instance or authorized steward within one ring | Return the unique instance ring on retry. Require the published rules and current steward authority. Refuse `wrong_steward`. |
| `join`, `accept`, `leave` | Verified person for their own membership | Check intended recipient, expiry, single use, affiliation and terms. Return `invitation_invalid`, `approval_pending` or `terms_changed`. |
| `preview`, `approve_plan` | Verified device owner | Show effective limits, unused amounts, local hours and blocked profiles. Commit only the reviewed revision. Refuse `invalid_plan`. |
| `qualify`, `renew` | Authorized broker and local supervisor | Require compatible enrollment, approved scope and current profile proof. Return `binding_missing`, `qualification_missing` or `qualification_failed`. |
| `dispatch`, `reserve`, `deliver`, `accept_result` | Authenticated source, scheduler, host and domain respectively | Follow the ordered checks below. Re-evaluate even between consecutive steps. |
| `terminate`, `reclaim` | Supervisor with scoped evidence | Clear each verified component once. Report `cleanup_pending` for uncertain charges. |
| `pause`, `stop`, `resume`, `disable`, `withdraw` | Owner for the device or selected scope | Persist restrictions first. Report `draining`, `stopped`, `reconcile_pending` or `withdrawn` as applicable. |
| `usage` | Owner or authorized steward | Filter by device ownership or the steward's own ring before aggregation. Deny foreign scope. |

Unverified people may begin personal verification. Anonymous discovery and
starting verification issue no work or membership. The managed route requires
tenant authorization and compliance before Microsoft handoff. Never auto-switch
routes. For a Linux profile, represent verified WSL 2 and a dedicated supported
Ubuntu distribution as setup evidence. Check restart consent again before any
further change. Qualification uses a bounded test-only grant for one harmless
fixture. It cannot release ordinary inputs.

## Attempt checks in order

Return the first failed check. Keep independent gate outcomes in the evidence.
Missing, expired or unknown evidence denies the affected step. Check before
dispatch, reservation, input release and result acceptance, using the current
parent records and the existing reservation where applicable.

1. Match authenticated origin, instance and tenant, ring, immutable job,
   attempt, installation, worker, profile and destination. Reject an ambiguous
   binding or label-only request with `scope_mismatch`.
2. Require an active membership, current terms, explicit device choice,
   work consent, valid negotiated binding and fresh qualification. Set expiry
   at the earliest parent deadline. Revocation wins over cached state. Return
   `authority_revoked`, `authority_expired` or `selection_missing` as applicable.
3. Require source release for this data class and actual trust tier, including
   private work. Community work excludes private inputs, patient records and
   customer secrets. Volunteers receive only public or expressly released
   non-sensitive inputs. Deny `release_denied` before delivering any bytes.
4. Verify per-attempt isolation of identity, directories, caches, inputs,
   outputs and cleanup, plus enforcement of all limits. Refuse
   `isolation_unproven` or `limit_unsupported`. Retain uncertain capacity.
5. Intersect device and ring schedules in the named local zone, idle and
   battery policy, effective controls and both budgets. Evaluate a UTC instant
   against half-open local windows. Missing time evidence blocks admission.
   Repeated local times use the supplied offset at each instant. Wait for
   `unavailable` or `capacity_exhausted`. Count a held reservation only once.
6. Release inputs only to the bound live reservation. For a result, require
   current authorization, the original destination and independent verification
   by the owning domain. Refuse `result_unverified`. Never route a retry elsewhere.

## Changes during work

Pause blocks new admissions. An existing approved attempt can drain only
within its original scope until the earlier of grant expiry and disclosed
deadline. Stop cancels grants and requests immediate termination. Loss of
availability suspends or stops work under the agreed policy. A reduction
blocks affected admission immediately until enforced. Require fresh approval
for increases, wider hours or broader work. Preserve unaffected grants within
their original bounds and recheck them against the current device revision.

Disable removes one device selection. Leave, revocation or lost eligibility
ends affected grants across devices. Withdrawal ends all grants for one
installation. Rejoining starts with no selections. Revoke centrally even while
offline. The host stops at loss of required authority. Reject late results,
expose pending cleanup and reconcile before resuming. Keep unrelated files,
accounts, installations and distributions intact.
