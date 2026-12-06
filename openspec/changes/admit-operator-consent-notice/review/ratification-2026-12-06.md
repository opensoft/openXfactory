# Proposal Ratification: admit-operator-consent-notice

Status: ratified for proposal scope only
Decision recorded: 2026-12-06
Authority: Brett Heap (repository owner), in session

Authorization received on 2026-12-05 (America/La_Paz): “Ratify once green
but keep it in draft.” This decision applies to [draft PR #1376](https://github.com/opensoft/openXfactory/pull/1376)
at baseline `bb6a6caa9e648b2cad6a6ac4b96d3531ef4d58ba`. At that head, the
[hosted pytest and Sonar workflow](https://github.com/opensoft/openXfactory/actions/runs/47605040929)
and the other PR checks passed, and [Codex reviewed the same head with no findings](https://github.com/opensoft/openXfactory/pull/1376#issuecomment-7451016972).
The only difference from the original proposal commit is the generated
per-change OpenSpec ledger row.

## Decision

Ratify the proposed hosted-only, default-disabled, non-dispatching
`operator-consent-notice` boundary. A notice would be private and
non-authorizing; it would leave the workload paused. This decision does
not admit an operation to the live register, authorize a merge or
realization, enable delivery, dispatch work, or grant release authority.
Checkpoint freshness, the concrete register representation, and private
recipient policy still require a separately reviewed realization.

## Reviewed proposal artifacts

| Artifact | SHA-256 of Git blob contents |
| --- | --- |
| `.openspec.yaml` | `cd318103256715a8f4d073cba5c7e8b660d48e341b5153f9a2386e41edf43a3a` |
| `proposal.md` | `da0961eaacb5b4ccf886218d7b98d8826b334a39abe00e1eb8a361380760b4b3` |
| `design.md` | `1ffb1a03a6f4e3bfe524a34d6e2f819fcd257d714a81b9682d367f0f464bdf0c` |
| `specs/clearing-dispatch-boundary/spec.md` | `40ea1b2b97b31925ba69f903c1dc0ee6ed3083d3adfa3df4fe47bdf734699236` |
| `tasks.md` | `1750e5a8bc266fa5f3f228e190f0442c716a9498ff511d89e4db5595324a7d24` |
