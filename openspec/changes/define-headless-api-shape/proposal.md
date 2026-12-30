---
Status: ratified
Ratified: 2026-12-30 by Brett Heap at 7e1e4969e (review/ratification.md)
Authored: 2026-12-30
Kind: governance
code_surface: openxFactory
target_release: implemented
sequenced_after: [standardize-headless-api-first-factories]
---

# Give every headless factory the same API shape

## Why

The [ratified headless standard](../standardize-headless-api-first-factories/proposal.md) says how a factory must behave when no UI is running. It leaves the routes, replies and error codes to each domain, so two factories can both conform and still need different clients.

That is already happening. codeXfactory and opsXfactory chose different routes, versions and error replies. A search of medXfactory, adXfactory and labXfactory found no published API contract yet, so now is the cheapest time to agree on one.

Two more gaps showed up while codeXfactory was being built:

- **Work needs an end state.** Without one, a failed operation can block later work for ever.
- **The shared check can't test a real factory.** It [refuses](../../../scripts/headless_profile/suite.py) every inventory except its own fixture's.

## What Changes

Add an opt-in API shape, version 1, on top of the headless standard.

- **Common routes and replies** for identity, capabilities, commands, operation status, evidence, human decisions and readiness. Domains add their own read routes beside them.
- **One operation record** with fixed states and reasons. Every operation can reach an end, and uncertain work ends only with safeguards.
- **Base error codes that domains extend.** Each domain code names the base code it belongs to. A client that has never seen the domain acts on the base code alone.
- **One layout:** separate API, application services, workers and clients.
- **Reusable evidence.** An unrelated merge doesn't force a new check.
- **A check that runs against a real factory** in its isolated test lane.
- **openXfactory goes first.** Its planned [control API](../../../docs/runtime-services-plan.md) uses this shape from its first version.

Existing routes stay. A domain maps them to the shape and moves clients over when it is ready.

## Capabilities

### New Capabilities

- [`factory-api-shape`](specs/factory-api-shape/spec.md) defines the routes, records, codes, layout and check.

### Modified Capabilities

- [`factory-api-first`](specs/factory-api-first/spec.md) says today that the profile requires no common error codes. That stays true for a domain that has not adopted the shape. A domain that has adopted it uses the base codes.

## Impact

- **openXfactory** gains a contract document, a new edition of the profile declaration, a starter and a wider check. The [design](design.md) lists the parts and the order.
- **codeXfactory** is the closest match, and its nine error codes are all in the base set. Its v1 stays frozen and can't conform as it is. The [design](design.md#what-codexfactory-would-have-to-change) lists the gaps.
- **opsXfactory** can adopt the read-only part first. Its report service would need the common read routes and error body.
- **Other domains** can start from the starter.

Nothing becomes mandatory. The [pause of 27 December 2026](https://github.com/opensoft/openXfactory/pull/1399) covers exemption, mandatory-edition and release work, and stays in force. Its reason, that no factory uses the profile yet, applies here too, and the owner [decided to start anyway](review/ratification.md). Each domain decides on its own adoption.
