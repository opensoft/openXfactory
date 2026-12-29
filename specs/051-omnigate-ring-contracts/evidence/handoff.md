# Omnigate Rings release and adoption handoff

Status: record
Kind: handoff
Date: 2026-12-24

The [candidate qualification](qualification.md) covers the upstream decision
contract. This record defers activation for all seven consumers until each
provides its own decision. A deferral describes what this feature releases.
It does not claim that a downstream owner has signed or completed a review.

```json
{
  "kind": "adoption_status",
  "schema_version": "candidate.1",
  "evidence": "offline_only",
  "release": "deferred",
  "personal_pilot": "deferred",
  "managed_pilot": "deferred",
  "owners": {
    "identity": "deferred",
    "installer": "deferred",
    "managed_delivery": "deferred",
    "broker": "deferred",
    "worker": "deferred",
    "dispatch": "deferred",
    "domain": "deferred"
  }
}
```

## Evidence needed for each decision

| Owner | Evidence required before adoption |
| --- | --- |
| Identity provider | Verify a personal account, link a second login with proof of both identities, recover access and demonstrate that no membership or work rights appear automatically. |
| xFactory-Installer | Verify publisher and digest of one signed download and signed update. Reject incompatible versions and show independent installation and work consent. Demonstrate cancel, accessible retry and recovery after restart. |
| OpsXfactory and CloudPC-Install | Demonstrate the authorized Microsoft management route and its compliance checks. Reject a managed restriction on either path. Keep tenant credentials out of the package. |
| Enrollment broker | Obtain separate approval for the successor binding. Show revocation, renewal and version negotiation with explicit public subjects, one host and multiple scoped workers. Confirm v1 retains its existing meaning. |
| OmniWorker-Install | Show a dedicated environment, verified WSL 2 and supported Ubuntu where needed, per-attempt isolation, hard resource limits, delayed cleanup and preservation of unrelated installations. |
| Omnigate dispatch | Verify the authenticated source and current consent at reservation and delivery. Demonstrate concurrent last-slot admission across workers, no borrowing, rejection of foreign inputs and single release of charges. |
| Participating factory and ring steward | Confirm invitation, membership, terms and data policy separately. Verify release for the actual trust tier, reject foreign or withdrawn results and document the domain's own verification and use decision. |

## Contract publication

The release owner must record the merged revision, reviewed differences,
compatibility results, [case inventory](../../../scripts/omnigate_rings/data/cases/index.json)
and [qualification evidence](conformance.json). Allocate versions at the
release cut under the [versioning policy](../../../docs/contract-versioning-policy.md).
Publish file schema versions, bundle manifest, file digests and changelog
together. The annotated contract tag must identify the exact release commit.
Consumers record the pinned commit, validated digests, profile, test outcome,
decision, approver and time. A breaking schema needs explicit migration notes.
The candidate identifier is ineligible for production negotiation.

## Pilot acceptance and rollback

Use two separate records, one for a consenting personal installation and one
for an administrator-approved managed pilot. Each records a synthetic device
alias, owner, permitted configuration, signed build, approved profile, expiry,
operator, sanitized evidence references and observed outcomes. Check preparation
and restart recovery, a bounded harmless test per selected ring and profile,
the wrong-source refusal, isolation between attempts, hours, power limits,
concurrent quotas, retained storage, revocation and offline withdrawal.
A test failure leaves the affected profile disabled. Real jobs require
a separate positive activation decision by the owning factory.

On rollback freeze joins and grants for the affected version, cancel active
authority, deny late results, confirm termination and reconcile retained bytes.
Show outstanding cleanup separately for offline devices. Restore a verified
prior version only if it enforces current restrictions. Preserve other owners'
files and distributions. Repeat consent and qualification before resuming.
Document the restored revision, remaining charges and operator confirmation.
