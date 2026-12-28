# Architecture diagrams

Status: draft
Kind: reference
Repository context: openXfactory

Ten diagrams explain the whole system, from the big picture down to one job. Read them
in order, or open the one you need.

| Diagram | Shows |
| --- | --- |
| [The full system](full-system.md) | How xMind, xMesh and xMuscle fit together. |
| [Inside the Foundry](inside-the-foundry.md) | How a job reaches the right machine. |
| [Inside a job](inside-a-job.md) | How openBot keeps an agent within its limits. |
| [An omniWorker and its parts](omniworker.md) | Where each part of a lasting worker is kept. |
| [One job from request to result](job-lifecycle.md) | The order of checks, and who makes each one. |
| [Which repo owns what](repo-map.md) | Where to make a change. |
| [Inside xMesh](inside-xmesh.md) | How conversation, approved work and memory stay separate. |
| [Inside xMuscle](inside-xmuscle.md) | The Foundry beside the other engines that do work. |
| [Access and keys](access-and-keys.md) | How workers, machines and jobs get limited access. |
| [Inside xMind](inside-xmind.md) | A proposal for changing its approval service or AI reviewers. |

These pages explain the design. They do not approve or change it. Contracts and
ratified specifications decide how things work.

## Status labels

Much of this system is not running yet. Each part's label gives its state on
December 28, 2026.

| Label | Meaning | Color |
| --- | --- | --- |
| In use | Used for real work today | Green |
| Testing | Has working code, used only in tests or pilots | Blue |
| Built, not live | Code exists, but no service is deployed | Blue |
| Rules agreed | Ratified rules, with no claim that a service runs | Orange |
| Draft or proposed | A design that is not agreed yet | Orange |
| Planned or later | A decision or an outline, with nothing built | Gray, dashed outline |

White boxes have no single state. They are outside the diagram's subject, or their state
varies, as it does between factories.

## Keep them correct

- Change a diagram in the same pull request as the design it shows.
- Update a part's label when its state changes, and the date above with it.
- Show only shared architecture. This repository is public, so leave out machine names,
  client details, credentials and known weaknesses.
- Put detail about one part in that part's own `-spec` repository and link to it.
- Take names from the [naming proposal](https://github.com/opensoft/openXfactory/pull/1392).
  Several of its diagrams overlap with these. Keep one version of each when it lands.
