# Implementation plan for Omnigate Rings shared contracts

Status: draft
Kind: implementation plan
Branch: `051-omnigate-ring-contracts`
Date: 2026-12-23

## Summary

A person can sign up independently, approve an installation and choose a
different mix of private and community work on each computer. The contract
must answer three questions at every attempted transfer. Who authorized this
source on this computer? Which inputs may it see? What capacity is still
available under both limits?

Implement the [specification](spec.md) as versioned records, offline decision
rules and shared test cases. Compare two independent consumers against
reviewed outcomes. The [owner decision](../../openspec/changes/add-omnigate-rings/review/ratification.md)
covers the upstream feature. The signed Windows app, broker successor, device
enforcement and factory activation each require their own acceptance.

## Technical Context

| Topic | Decision |
| --- | --- |
| Language and version | Python 3.12 for the reference validator. Node.js 22 for an independently written conformance reader. |
| Primary dependencies | Repository CI versions of jsonschema, referencing, rfc3339-validator, PyYAML and pytest. Node uses its standard library. |
| Storage | Closed JSON Schema 2020-12 records, reviewed JSON examples and in-memory state for one replay. No external storage or network. |
| Testing | pytest for schemas, model transitions, invariants and existing contract compatibility. Compare both readers with independent expected records. |
| Target platform | Linux CI and local WSL. Device behavior is represented by synthetic evidence, including Windows restart and Linux profile preparation. |
| Project type | Neutral contract definitions and a deterministic command line validator. |
| Performance goals | Index records once per case. Each plan preview visits each selection once. Process one case at a time. No sleeps, retries against services or timing-dependent results. |
| Constraints | No credentials, personal records, real workloads or implicit grants. Fail closed on unknown evidence. No changes to released v1 or domain policy. |
| Scale | 12 requirements, 36 named scenarios and four cross-cutting checks. Include two customers, three communities, two installations, multiple profiles and simultaneous requests. |

## Constitution Check

Apply the [project constitution](../../.specify/memory/constitution.md) at
intake and repeat the check against the design. These are planning findings.
Execution gates remain open until the corresponding evidence exists.

| Principle | Before research | After design |
| --- | --- | --- |
| I · Neutral core | Pass. One common decision vocabulary. | Pass. Domain owners supply release and verification decisions. No customer logic in the validator. |
| II · Governed change | Pass. Ratification identifies the original eight files. | Pass. One feature owns implementation. Verify proposal merge before integration and green realization before archive. |
| III · Lifecycle | Pass. Decision is a record. Feature is a draft. | Pass. Preserve both states and index every new document. |
| IV · Artifacts | Pass. Only synthetic examples are in scope. | Pass. Closed, versioned kinds with repository-relative references and no credentials. |
| V · Validation | Pass. Every source scenario has a review owner. | Pass for design. Require strict pinned validation, affected checks, paired examples and zero unexplained comparison differences before promotion. |
| VI · Release | Pass. No version reserved. | Pass. Isolate candidates until the coordinated contract release. Require exact revision and inventory evidence for adoption. |
| VII · Authority | Pass. Separate person, device, steward and domain decisions. | Pass. Recheck at each transfer, bound grants by their parents and preserve denials after reconnect. |

## Project Structure

### Documentation

- [Research](research.md) explains the integration choices and rejected alternatives.
- [Data model](data-model.md) defines records, transitions and resource accounting.
- [Decision contract](contracts/decisions.md) defines callers, checks and results.
- [Conformance contract](contracts/conformance.md) defines inputs, expected evidence and comparisons.
- [Quickstart](quickstart.md) separates current planning checks from future implementation checks.
- [Requirements checklist](checklists/requirements.md) and [traceability](traceability.md) anchor the [tasks](tasks.md).

### Source code at the repository root

```text
scripts/validate-omnigate-rings.py          offline CLI
scripts/omnigate_rings/
  data/schemas/                            provisional shared records
  data/cases/                              synthetic inputs and reviewed expectations
  loader.py, replay.py, decisions.py        validation and ordered evaluation
  participation.py, setup.py               admission to setup and qualification
  rings.py, membership.py, attempts.py     source selection and transfers
  budgets.py, reservations.py               bounds and atomic accounting
  controls.py, reporting.py                withdrawal and visibility
tests/omnigate_rings/
  test_*.py                                positive, refusal and compatibility tests
  independent/                             second consumer and its tests
specs/051-omnigate-ring-contracts/evidence/ future sanitized reports and owner decisions
```

The candidate package stays outside the published inventory during review.
At realization, reconcile against the then-current release and promote the
approved artifacts together. Avoid two mutable sources of the same records.
Keep the offline harness pointed at the reviewed bytes.

## Delivery and verification

1. **Phase 0** establishes the [existing authority boundaries](research.md).
   No public binding can be issued through the current worker contract.
2. **Phase 1** defines input records and observable outcomes. Walk through
   signup, a clinic-only installation and a mixed device with a contributor
   and steward. Record unresolved feedback before implementation.
3. **Phase 2** follows the [task sequence](tasks.md). The first demonstrable
   slice ends with an approved setup and zero work rights. Combine scope,
   resource and withdrawal checks before asserting that any attempt qualifies.
   Each slice has independent synthetic tests.
4. Run Spec Kit analysis before implementation. Resolve critical findings,
   record lesser dispositions and rerun affected checks. Require all 40 case
   families to agree across readers, including the failure controls. Record
   the contract revision, exact inputs, test results and reviewer decisions.
5. Qualify the upstream package separately from release, broker enablement,
   factory adoption and personal or managed pilots. A failed comparison
   blocks publication. A withdrawn version closes admission, rejects late
   results and requires reconciliation before use of any prior version.

## Complexity Tracking

No constitutional exception is needed. The second consumer tests independent
interpretation of the shared examples. It supplies no service or deployment.
