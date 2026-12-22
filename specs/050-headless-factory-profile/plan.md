# Implementation plan · Headless factory profile

Status: draft
Kind: implementation plan
Branch: `050-headless-factory-profile`
Date: 2026-12-21

[Specification](spec.md) · [Ratification](../../openspec/changes/standardize-headless-api-first-factories/review/ratification.md) · [Tasks](tasks.md) · [Coverage](traceability.md)

## Summary

Deliver an opt-in check and reusable offline components. Start with an independent caller
recovering an operation across a lost acknowledgement. Then exercise real request paths on
an isolated target and demonstrate that a known fault fails. Keep provisional code outside
the bundle until all three owners have returned evidence and the final digest is qualified.

The upstream feature supplies the profile, artifacts, checks, starter and pilot briefs.
Each adopting domain owns its API, services, authorization, identities, data, deployment
and operational tests. The managing factory owns changes to registered managed subjects.
Only the [owner-approved scope](clarify-questions.md) may proceed.

## Technical context

| Concern | Implementation choice |
| --- | --- |
| Runtime | Python 3.12 for repository validators and driver, Node 22 for the independent second interpreter. Use the pinned Python dependency set and standard Node facilities. Keep the document suite compatible with Python 3.14. |
| Inputs | Closed versioned JSON documents, ordered decision tables and neutral vectors. Bind HTTP surfaces to their published OpenAPI operations. Use domain extensions for business fields and codes. |
| Persistence | No shared database. Owners must demonstrate atomic admission, durable observations, fencing, restore history and scoped evidence. Test fixtures use disposable isolated state. |
| Interfaces | [Profile, commands and tables](contracts/profile.md), [conformance and pilots](contracts/conformance.md), [records and transitions](data-model.md). |
| Verification | Pytest, direct two-language execution, generated schedules, independent effect observations and digest checks. Use the [quickstart](quickstart.md) to distinguish checks available now from planned commands. |
| Operating limits | Each declaration supplies retry budgets, progress bounds, observation periods and permitted environments. Validate finite bounds and test at, before and beyond each limit. Do not invent one global runtime deadline. |
| Scale | 15 upstream requirements and 78 scenarios, expanded by caller, supported tuple, environment, authority case and fault order. Three distinct pilot outcomes are required. Preserve exact case identities across shards. |

## Constitution check

Review against [the repository constitution](../../.specify/memory/constitution.md), adopted
for bootstrap and still marked draft. The same constraints apply before design and after
review of the contracts.

| Principle | Before design | Design disposition and implementation gate |
| --- | --- | --- |
| I · Neutral core | DTN-027 is a promoted candidate for shared behavior. | Keep domain examples in owner briefs and use opaque resource fixtures in shipping artifacts. Refuse required domain fields. |
| II · Governance | Explicit owner decision on the exact packet. | One implementation feature with two-way links. Archive waits for merged green evidence. |
| III · Lifecycle | Decision and original inventory are preserved. | Planning artifacts remain draft. Acceptance, release and deployment each need their own record. |
| IV · Artifacts | Index all planning documents. | Use versions, kinds and relative paths. Keep evidence redacted and verify inventory and link integrity. |
| V · Validation | Strict pinned OpenSpec and affected repository gates apply. | Require exact test sets, bounded CLI checks, both interpreters, negative controls, no skipped mandatory cases and measured release evidence. |
| VI · Releases | No version reserved or existing pin moved. | Keep the separate provisional manifest outside the bundle. Publish only after reviewed reports, verified inventory, tag and readback. |
| VII · Authority | A client cannot confer authority. | Reevaluate permissions and ownership before effects and reads. Block unknown, uncertain or missing evidence and require human-only decisions where applicable. |

Both design checks pass within this scope. The neutral library and verifier are governed
reference implementations. The target remains domain-owned. The provider double is a
test-only component and introduces no deployed upstream service.

## Project structure

### Documentation

- [Research](research.md) explains integration choices and rejected alternatives.
- [Specification](spec.md), [clarifications](clarify-questions.md) and
  [quality checklist](checklists/requirements.md) describe the boundary.
- [Data model](data-model.md), [component contract](contracts/profile.md) and
  [evidence contract](contracts/conformance.md) define implementable interfaces.
- [Task list](tasks.md), [scenario map](traceability.md) and [quickstart](quickstart.md)
  carry execution order, independent tests and verification instructions.

### Future source layout

| Path | Responsibility |
| --- | --- |
| `scripts/headless_profile/data/` | Provisional versioned schemas, decision data and reusable expected vectors. |
| `scripts/headless_profile/` | Independent evaluators, semantic checks, pin verification, driver, test-only double, result adjudication and release checks. |
| `scripts/validate-headless-profile.py`, `scripts/check-headless-architecture.py`, `scripts/validate-headless-evidence.py` | Thin command entry points with documented exit classes. |
| `templates/headless-profile/`, `scripts/apply-domain-starter.py` | Explicit opt-in scaffolding and idempotent upgrade behavior. No mandatory defaults. |
| `tests/headless_profile/` | Contract, fault, interoperability, controlled restore and release-gate tests. |
| `specs/050-headless-factory-profile/pilots/`, `specs/050-headless-factory-profile/evidence/` | Owner briefs and redacted evidence references. Keep domain execution out of upstream code. |
| `scripts/hermes_runtime_validation/release.py`, `contracts/` | Conditional release inventory integration only at the separate Phase 8 publication gate. |

## Eight phases and advancement

The phase numbers follow the ratified design. Phases 1 and 2 record completed governance
decisions as inputs. Their tasks implement checks on those inputs. A checkbox denotes
implementation evidence, never a second vote on ratification.

| Phase | Work and owner | Exit evidence | Hold or reverse |
| --- | --- | --- | --- |
| 1 · Register | Upstream verifies all source observations, ownership and exclusions. | Historic inventory and promotion boundary verified, drift described. | Resolve missing history without rewriting the approved baseline. |
| 2 · Architecture | Upstream freezes acceptance identities and authority rules. | Exact coverage for every operation, role, outcome and scenario. | Block any missing mapping or weaker invariant. |
| 3 · Components | Upstream builds the offline validator, tables and two interpreters. | Independent expected results, refusals and reproducibility, including replay and takeover. | Reject substitution and keep the eligible prior version. |
| 4 · Conformance | Upstream proves dynamic behavior and starter isolation in disposable lanes. | Fresh challenges, dual controls, matrix, rollback, required CI and independent review. Publish the provisional commit and manifest only after landing. | Fail a missing proof, retain released checks, withdraw a faulty pilot digest. |
| 5 · Engineering | Upstream issues a brief, codeXfactory supplies integrated qualification. | Scope, ten blockers, follow-ups, independent receipt, browser and billing checks adjudicated. | Retain each affected adapter and reverse one component at a time. |
| 6 · Operations | Upstream issues a brief, opsXfactory supplies Python and report evidence. | Four audiences, bounded access, one collector and console-only reversal. | Restore prior client or report adapter and fence duplicate work. |
| 7 · Medical | Upstream issues a brief, medXfactory supplies approved synthetic evidence. | Distinct authorities, denial on revocation, recovery and one custody history. | Quarantine partial output and leave other scopes unverified. |
| 8 · Adoption | Upstream adjudicates all reports, prepares release evidence and verifies compatible adoption. | Explicit publication gate, verified release readback, one bundled pin, separate recorded decision or deferral on enforcement. | Withhold publication or remain opt-in. Defer any mandate lacking the separate authority and full warning minor. |

## Delivery and rollback

Phase 3 is the offline MVP. Phase 4 is the first independently testable adoption candidate.
Review it separately before landing on main. After merge verify the realized bytes and
record the commit externally. Continue the same feature backlog in subsequent reviewed
increments based on that landing. Never require an unmerged commit to certify its own merge.

After Phase 4, draft and test the three briefs independently. A missing pilot report
must not prevent the other briefs from reaching their owners. A failure or material digest
change returns to the affected component and repeats both language checks and affected
pilots. All pilot results join at Phase 8. Separate a publication candidate, an authorized
cut and post-merge verification. Keep release metadata changes atomic. Leave actual managed
switches, domain changes, assembly updates and any breaking release to their owners.

## Complexity tracking

No constitutional exception is proposed. Two interpreters prove portability. A separate
pilot checkout prevents a contract release from silently changing. Consolidation is tested
at Phase 8. The [research record](research.md) explains the trade-offs.

## Governed invariants

- `scripts/headless_profile/` — behavior, refusal rules, digest membership and eligibility.
- `tests/headless_profile/` — coverage identities, controls and decision expectations.
- `templates/headless-profile/` — domain starter behavior and preservation of local overlays.
- `specs/050-headless-factory-profile/` — owner boundaries, task provenance and acceptance records.
