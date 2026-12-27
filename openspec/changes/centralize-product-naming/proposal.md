---
Status: ratified
Ratified: 2026-12-27 by Brett Heap at 1c5981e20 (review/ratification.md)
Authored: 2026-12-25
Kind: governance
code_surface: none
target_release: implemented
---

# Give xFactory one source of truth for product names

## Why

The [earlier architecture guide](https://github.com/opensoft/openXfactory/blob/19c49da80db290dcd3945565a39735c0dca748d1/docs/architecture.md#xfactory-foremen) used
“Formen” for the management stack while the
[engineering dashboard](https://github.com/codeXfactory/codeXfactory/blob/d59bc7e84011a93eb27ddbcc1a8093c382af0884/packages/qa-framework/public/foremen.js#L178)
uses it for three leaders. Writers also need a consistent way to distinguish
an execution capability, the platform providing it and a particular worker.

## What Changes

- Make [Product naming and terminology](../../../docs/product-naming-and-terminology.md)
  the single source of truth for shared terms, spelling, aliases, naming
  decisions and diagrams. Link to its sections from guides and domain docs.
- Name the [three architectural parts](../../../docs/product-naming-and-terminology.md#the-three-parts)
  xFactory Mind (xMind), xFactory Mesh (xMesh) and xFactory Muscle (xMuscle).
  Distinguish the architecture from providers and from connected systems.
- Use [Forman and Formen](../../../docs/product-naming-and-terminology.md#mind-and-its-leaders)
  for one team leader and the three leaders in a work context. Use xMind for
  the complete management teams and shared services.
- Place [the Foundry under xMuscle](../../../docs/product-naming-and-terminology.md#the-foundry).
  Show how omniGate, Omnigent, omniNodes and omniWorkers handle an assignment.
  Keep Interlock proposed for xMesh.
- Show how a [Dreamer and a Simulator](../../../docs/product-naming-and-terminology.md#worker-roles)
  fit the existing worker classes, where they can run and who reviews their outputs.
- Preserve the released layer names, machine identifiers, product records,
  domain aliases and contracts. Explain historical usage in the reference.

## Naming decision

On 2026-12-26 Brett Heap directed “put the Foundry under xMuscle and make
this the single source of truth for our terminology.” This supersedes the
original suggestion to use Foundry for xMind. It selects the platform name
and its scope. The [ratification record](review/ratification.md) identifies
the approved revision and the scope of the documentation change.

## Capabilities

### New Capabilities

- [`product-naming`](specs/product-naming/spec.md) governs how shared names
  are recorded, used, reviewed and changed.

### Modified Capabilities

None. The existing [layer vocabulary](../../specs/layer-vocabulary/spec.md),
[worker archetypes](../../specs/omnigent-domain-overlay/spec.md) and
[repository boundaries](../../specs/repo-boundary-governance/spec.md)
remain in force.

## Impact

The [design](design.md) scopes adoption to openXfactory documentation.
The [tasks](tasks.md) cover review, reconciliation and publication.
This change affects terminology only. It grants no operational authority
and changes no runtime, installation, worker registration or contract.
