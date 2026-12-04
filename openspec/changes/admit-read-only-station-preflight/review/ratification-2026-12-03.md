# Ratification: admit-read-only-station-preflight

Status: ratified for scoped realization
Decision date: 2026-12-03
Authority: Brett Heap, in this session

Authorization received: “Ratify the upstream proposal and land the
contract and xFactory pin once reviews pass.”

The decision admits only the proposed `station-preflight` scope: one
dedicated QA lane, no offline-test action, no repository credentials on
the worker, hosted sanction and release-control checks, and read-only
origin-correlated evidence. Landing is conditional on the normal reviews
and checks; ratification is not a review approval or evidence of a run.
Private station and account bindings remain outside this repository.

Reviewed proposal artifact SHA-256 values:

| Artifact | SHA-256 |
| --- | --- |
| `.openspec.yaml` | `c52bfa31539e92018f33587cc2945196ba2b1cd8be306e9a016a269a75d3a7c5` |
| `proposal.md` | `dc66bff8509ab97d6ab440827fd3359608366707201275c9e89a7d662e54ee60` |
| `design.md` | `1da78f3c2dde81c5aa7416c923dc26ba9625bbd96194cf8aaceefe407ed12a58` |
| `specs/clearing-dispatch-boundary/spec.md` | `b23e55e6236a3d712a6ee270aeee63ee597ab85814f4fd13a4f6ceb11493004f` |
| `tasks.md` (before applying) | `ae3b4a298153f430841d59dbb8698eac252310142d59d20e8eb5075663fe9d49` |
