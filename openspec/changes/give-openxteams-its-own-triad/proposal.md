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

xMind's teams run almost entirely on **Hermes Agent** today, and little of what makes them ours
is kept apart from it. If Hermes is replaced, the teams' roles, memory and rules should stay.

A separate repository makes that boundary hard to cross by accident. It holds our teams, and the
one adapter that lets Hermes run them.

An **xMan** is one agent on a team, and two or more are **xMen**. The xMan who leads a team is its
**Forman**, and two or more leaders are **Formen**.

## What Changes

- **Create a public Triad for openXteams.** `openXteams` is the main repository, with
  `openXteams-spec` and `openXteams-code` inside it. Creating them needs the owner's
  separate go-ahead.
- **Let openXmind select it,** at an exact tested version. Nothing else selects it directly.
- **Make every xMan an omniXworker,** a lasting agent with its own ID, role, limits and approved
  memory. That record is the master.
- **Run xMen on Hermes Agent first.** An adapter builds a Hermes profile from the worker's
  record. Another adapter could run the same xMan on a different agent program.
- **Keep Hermes behind adapters.** Nothing else calls it directly. The approval service is also
  called Hermes. It and its own adapter together are openXapproval.
- **Give each team one Forman,** a title that an existing role holds, with clear limits.
- **Let each assembly wire its parts together.** The main repository of xMind, xMesh or xMuscle
  records which API version each part offers and needs, and how the parts connect.
- **Name the first five services:** openXteams, openXapproval with openXrecord inside,
  openXagent, openXmem and omniXgate. Other shared parts start as packages.
- **Set the pattern for other parts.** xMind, xMesh and xMuscle become assemblies that select
  their parts. Each part gets its own Triad when it has something of its own to release.

## Capabilities

### New Capabilities

- [`agent-teams`](specs/agent-teams/spec.md) sets how xMen run as omniXworkers, how a job reaches
  the right one and which standing policy allows it.

### Modified Capabilities

- [`factory-component-assembly`](specs/factory-component-assembly/spec.md) gains openXteams
  as a component that openXmind selects, the rule for giving other parts a Triad, the wiring
  that each assembly records, and the rules for services and for Hermes.
- [`roles-authority-model`](specs/roles-authority-model/spec.md) gains the Forman: who holds the
  title, what a Forman may settle, who stands in and what stays out of reach.

## Impact

- **openXmind, then openXfactory,** each need a reviewed change. Their checks refuse an extra
  component today, so each must learn this one.
- **Domain factories** that check the whole chain need the same update before they select a
  version with openXteams in it. Until then they keep their current selection. Their Hermes role
  files stay where they are and become a source for the worker records.
- **Published contracts keep their Hermes names** until a major release.
- **The tenant team keeps its ten decision makers.** The Company Policy Lead holds the title of
  Tenant Forman.

### Drafts this depends on

The owner chose on December 29, 2026 to ratify the first two before this one. They are not on
`main` yet, so `sequenced_after` cannot name them. It gains them when they land.

| Draft | What this needs from it |
| --- | --- |
| [Foundry and worker rules](https://github.com/opensoft/openXfactory/pull/1404) | The omniWorker record, its check-out and its check-in. It needs changes too. Today it lets omniGate pick the worker and allows one active copy, while the owner decided that omniManager picks and that several copies may run. It must also match a job to an exact team and subject, and it still says "Foreman". |
| `make-approval-service-replaceable`, on the branch `spec/xmind-adapters` | The approval operations and the approval service's adapter |
| [Shared naming](https://github.com/opensoft/openXfactory/pull/1392) | "Forman" and "Formen". It is ratified and not merged, and uses "Formen" for the three leaders together. Here it means any two or more, so #1392 needs an amendment. |
| [Names for the parts](https://github.com/opensoft/openXfactory/pull/1420) | The names of the parts, which are not agreed yet |

This change creates no repository, moves no file and changes no running service. The
[design](design.md) explains the choices, and the [tasks](tasks.md) list the steps.
