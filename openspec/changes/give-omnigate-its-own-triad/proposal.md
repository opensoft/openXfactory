---
Status: draft
Authored: 2026-12-29
Kind: governance
code_surface: openxFactory
target_release: implemented (staged assembly consumption after review)
sequenced_after: [split-factory-components]
---

# Give omniGate its own Triad

## Why

**omniGate** decides which worker and machine run an approved job. The
[ratified component layout](../split-factory-components/design.md) has no separate
place for it, so its code would grow inside openXfoundry.

Splitting it out later would be much harder than doing it now. This repository has seen
both cases.

| Earlier split | What moved | What it took |
| --- | --- | --- |
| Ring rules, five days old | 20 Python files. Two files elsewhere imported them. | [About two days](https://github.com/opensoft/openXfactory/pull/1409) |
| [openDox](../archive/2026-09-22-split-opendox-two-layer-product/proposal.md), long established | 319 files. 38 files that stayed still used them in 125 places. | 17 days from ratification to archive. A [bridge file](../../../scripts/carved_reach.py) of 1,385 lines is still in use. |

The omniGate service is not built yet, so this is the cheapest time to separate it. If the
split proves unnecessary, the code can move back into openXfoundry with nothing to untangle.

## What Changes

- **Create a public Triad for omniGate.** `omniGate` is the main repository, with
  `omniGate-spec` and `omniGate-code` inside it. Creating them needs the owner's separate
  go-ahead.
- **Let openXfoundry select omniGate,** at an exact tested version. Nothing else selects
  it directly.
- **Make openXfoundry the tested combination.** It proves that one version of omniGate, a
  launcher and the machine side work together.
- **Keep one omniGate for every factory.** A factory changes its settings, not the code.
- **Let omniGate run and be tested on its own.** Stand-ins take the place of the launcher,
  the machines and the other services. Nothing in such a test can start real work.
- **Move the ring rules first.** Their code is already public, in openXfoundry-code.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`factory-component-assembly`](specs/factory-component-assembly/spec.md) gains omniGate as
  a component that openXfoundry selects. The change that adds this capability is ratified
  and not yet archived.

## Impact

- **openXfoundry, openXmuscle and openXfactory** each need a reviewed change, in that
  order. The checks in openXmuscle and openXfactory refuse an extra component today, so
  each must learn this one.
- **Domain factories** that check the whole chain need the same update before they select a
  version with omniGate in it. Until then they keep their current selection.
- **Each omniGate change** takes one more selection step than it would inside openXfoundry.
- **The Foundry drafts** in [pull request 1404](https://github.com/opensoft/openXfactory/pull/1404)
  and [openXfoundry's draft](https://github.com/opensoft/openXfoundry-spec/pull/2) keep their
  rules. They need one wording update about where omniGate and the shared stand-ins are
  built.

This change builds no service, deploys nothing, enrolls no machine and moves no private
code. The [design](design.md) explains each choice, and the [tasks](tasks.md) list the steps.
