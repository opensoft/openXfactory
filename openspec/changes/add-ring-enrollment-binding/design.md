# Installation lease and logical workers

## Context

[Feature 051](../../../specs/051-omnigate-ring-contracts/contracts/decisions.md)
defines how to use an accepted binding. The broker must first derive it from
a trusted subject and a current device decision. Membership, work consent,
release and resource reservation remain independent.

## Goals / Non-Goals

A verified individual needs no employer. A managed host requires its tenant
and device identity. Never embed authentication material or accept a client
claim of identity, ownership or trust. Neither route enrolls a general runner.

## Decisions

1. The only negotiation value in this sandbox is `ring-binding.candidate.1`.
   Both issuer and client must explicitly select it. Refuse unknown, v1 or
   mixed protocols. Live endpoints must reject the candidate. Use a separate
   exchange so the old request parser never acquires new defaults.
2. Authenticate outside the request. The broker derives the subject class,
   subject and tenant, verified host, installation approval, policy revision,
   approved worker scopes and authority deadline. A person has no tenant.
   A managed device must match its managed role and tenant. An installation
   belongs to a single proven host and subject. Reassignment requires a
   separate installation identity. Worker identifiers are local to a host.
3. Persist one current row per installation. Compare the expected generation
   and serialize the replacement, worker set and operation receipt together.
   Issue starts at zero. Renew replaces the complete set under fresh proof
   before expiry. Revoke invalidates the whole set, including cached copies.
   Never recycle generations. A later issue needs a new decision.
4. Bind operation identity to actor, installation and exact ordered request.
   Check present authorization before reading a receipt. A retry returns
   historical metadata only. Reusing the ID for different bytes conflicts.
   Deny at expiry, after a policy change or on any scope mismatch.
5. An issued row must satisfy the [candidate schema](contracts/worker-enrollment/binding.schema.json).
   The broker filters this to one [051 binding](../../../scripts/omnigate_rings/data/schemas/binding.json)
   per worker after checking generation and time. A binding grants neither
   ordinary work nor data release. No credentials or runner API calls.

## Risks / Trade-offs

One host generation invalidates cached proofs for all its workers on renewal.
A full replacement preserves unrelated scopes and requires a fresh read.
An unavailable broker closes admission. Recovery reuses committed receipts
and never extends a deadline on retry.

## Migration Plan

Use the staged files below this change until T009. Publication requires
promotion into the versioned worker-enrollment family, migration notes,
manifest, annotated release tag and conformance evidence. Rollback disables
the successor and invalidates current bindings without converting them to v1.
