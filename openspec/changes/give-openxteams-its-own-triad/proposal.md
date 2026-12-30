---
Status: draft
Authored: 2026-12-29
Kind: governance
code_surface: openxFactory
target_release: implemented (staged assembly consumption after review)
sequenced_after: [give-omnigate-its-own-triad]
---

# Give openXteams its own Triad

## Why

xMind's management teams decide who may approve work and when a question goes to a person.
**Hermes** is the engine that runs them today. The teams are ours, and Hermes should be
replaceable, but nothing keeps the two apart. Role files, contracts and callers all use the
Hermes name or its interfaces.

A separate repository makes the boundary hard to cross by accident. If Hermes is replaced,
the new code goes in one place.

## What Changes

- **Create a public Triad for openXteams.** `openXteams` is the main repository, with
  `openXteams-spec` and `openXteams-code` inside it. Creating them needs the owner's
  separate go-ahead.
- **Let openXmind select it,** at an exact tested version. Nothing else selects it directly.
- **Keep all new Hermes code there.** Other parts use shared operations and never call Hermes.
- **Make each Foreman a real agent.** The Domain, Tenant and Subject Foremen each lead one
  team. Today the name covers only the layer.
- **Keep approval apart from the teams it judges.**
- **Let each assembly wire its parts together.** The main repository of xMind, xMesh or xMuscle
  records which API version each part offers and needs, and how the parts connect.
- **Name the first five services:** openXteams, openXapproval with openXrecord inside,
  openXagent, openXmem and omniXgate. Every other part starts as a package.
- **Set the pattern for other parts.** xMind, xMesh and xMuscle become assemblies that select
  their parts. Each part gets its own Triad when it has something of its own to release.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`factory-component-assembly`](specs/factory-component-assembly/spec.md) gains openXteams
  as a component that openXmind selects, the rule for giving other parts a Triad, and the
  wiring that each assembly records.

## Impact

- **openXmind, then openXfactory,** each need a reviewed change. Their checks refuse an extra
  component today, so each must learn this one.
- **The approval service** draft, `make-approval-service-replaceable`, keeps its rules. The
  Hermes side of its adapter would live in openXteams.
- **Published contracts keep their Hermes names** until a major release. New ones use neutral
  names.
- **Domain factories** keep their role files where they are. Each moves to the neutral format
  when its owner chooses.
- **The `Foreman` role** needs a definition for each of the three teams.

This change creates no repository, moves no file and changes no running service. The
[design](design.md) explains the choices, and the [tasks](tasks.md) list the steps.
