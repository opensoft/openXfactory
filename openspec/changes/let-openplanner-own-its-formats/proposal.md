---
Status: draft
Authored: 2026-12-31
Kind: governance
code_surface: none (This packet sets who owns openPlanner's formats. Selecting openPlanner, the factory's profile and the checks are separate changes.)
target_release: implemented (The rules take effect when they are approved. Each later change owns its own release.)
sequenced_after: [move-contracts-to-components, list-every-contract-in-releases, check-contract-moves]
---

# Let openPlanner own its formats

## Why

[openPlanner](https://github.com/opensoft/openPlanner) is a planner for working with AI agents. It is
a standalone product that has to run without openXfactory. openXplanner, the planning part of this
factory, will be built on it.

The ratified rules say that every new shared contract starts here. For openPlanner that would mean
that a standalone product can't change its own plan format without a change in openXfactory.

The owner decided on December 31, 2026 that openPlanner owns its plan format.

## What Changes

- **openPlanner's own formats live in openPlanner** from the start: a responsibility, a mission, a
  plan, a task, an estimate and the connector interface.
- **The factory decides when to use a new version.** It selects an exact version that passed its own
  tests, so a change in openPlanner never reaches a factory by itself.
- **The factory can be stricter, never looser.** A factory profile is a second check that runs after
  openPlanner's own, so it can only refuse more. It starts here.
- **Factory rules stay here.** Approvals, roles, required checks and the contracts between the
  factory's parts don't move. A plan that says "approved" is not an approval.

This is an exception for one named product. The rule for every other new shared contract stays as it is.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`shared-contract-ownership`](specs/shared-contract-ownership/spec.md): a new shared contract still
  starts here, except openPlanner's own formats
- [`factory-component-assembly`](specs/factory-component-assembly/spec.md): what those formats are, and
  how the factory uses them safely

## Impact

- **The openXplanner draft** in [pull request 1425](https://github.com/opensoft/openXfactory/pull/1425)
  says that the shared plan format starts here. After ratification it changes to point to openPlanner's format and a
  factory profile.
- **openPlanner** needs no approval from here to publish a format. It can't change this factory's rules.
- **Selecting openPlanner** needs its own change to the component tree, as omniGate did.
- This change moves no file, selects nothing and changes no running service.

The [design](design.md) explains the choices, and the [tasks](tasks.md) list the steps.
