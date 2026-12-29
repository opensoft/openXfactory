# Integration decisions for Omnigate Rings

Status: draft
Kind: research
Date: 2026-12-23

## Identity and personal participation

The [identity broker](../../contracts/identity-brokering/README.md) separates
a person from their organizational relationships. Use a provider instance and
verified subject to resolve a person. Keep invitation redemption, account
linking and device ownership as distinct events. Matching email addresses or
company names would let an unrelated login inherit a selection. Public signup
requires neither a customer purchase nor a tenant account.

The [intake standard](../../openspec/specs/workstation-intake/spec.md) owns
authorized management and Microsoft handoff. Choose the route first. One
signed release can serve both paths because a separate expiring decision
binds device, owner, configuration and reporting. A customer-specific binary
would couple consent changes to redistribution. Reject an embedded enrollment
credential, an unverifiable update or a personal route barred by policy.

## Enrollment and job compatibility

The [current request](../../contracts/worker-enrollment/worker-enrollment-request.schema.yaml)
and [lease](../../contracts/worker-enrollment/worker-lease.schema.yaml) describe
the existing enrollment subjects. Preserve their examples unchanged. Model an
explicitly negotiated successor binding as a synthetic prerequisite. Reusing
an engineer identity for an individual would misstate authority. The broker
owner must separately approve a successor before live use.

The [neutral envelope](../../openspec/specs/neutral-job-envelope/spec.md)
already identifies work. Bind a companion decision to its immutable identity,
one attempt and one authenticated source. A queue label can express routing
preference but cannot prove entitlement or data release. Re-evaluate at
dispatch, input delivery and result receipt so revocation between steps wins.

## Budget and concurrency

The [approved design](../../openspec/changes/add-omnigate-rings/design.md)
specifies integer basis points and separate job ceilings. Use exact integer
products, round down twice and account for overhead. A weighted queue can
borrow an idle source's allocation. Independent counters can both promise the
last slot. Apply one transaction to both limits and replay both possible
orders for contenders. Preserve outstanding charges when evidence is missing.
This proves the decision rule. A downstream supervisor must prove actual
concurrent enforcement and recovery on each supported profile.

## Reproducibility and publication

The repository already pairs [Python](../../scripts/headless_profile/evaluate.py)
and [JavaScript](../../scripts/headless_profile/evaluate.mjs) in another
contract feature. Use the [CI toolchain](../../.github/workflows/pytest-suite.yml)
and two independently written evaluators. Supply the same fixed clock,
offset transitions, ordered events and synthetic evidence. Keep expected
results out of both inputs. Generating expectations from one reader would
hide the same error in a second implementation.

Follow the [versioning policy](../../docs/contract-versioning-policy.md).
Provisional records can change during review. Allocate versions at realization,
publish the approved bytes in the coordinated inventory and retain the exact
revision and digests. A branch name cannot identify what a consumer verified.
