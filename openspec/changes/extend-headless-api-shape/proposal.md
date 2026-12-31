---
Status: ratified
Ratified: 2026-12-30 by Brett Heap at 3c99657e1 (review/ratification.md)
Authored: 2026-12-30
Kind: governance
code_surface: openxFactory
target_release: implemented
sequenced_after: [define-headless-api-shape]
---

# Let the API shape carry shared catalogues, private records and standing policies

## Why

The [API shape](../define-headless-api-shape/proposal.md) gives every factory the same routes, records and codes. Planning a shared client on top of it showed points that it leaves open:

- **Two factories can offer the same set of operations,** and a client can't tell from the contract.
- **Some records are private.** Whether a person may see them depends on what for, such as treatment or billing. A request has no place to say that.
- **A page that reloads** can't find the work that it had just requested.
- **A standing policy can approve routine work,** but a decision has no way to show that.
- **A client that waits for an answer** doesn't know when to look again.
- **Two rules disagree.** One says that finished work is final. The other says that a later withdrawal of its approval makes it `suspended`.

No record format or check has been released from the shape, and no factory is known to serve it. So this is the cheapest time to add them.

## What Changes

Add to version 1 of the shape:

- **Shared catalogues.** The contract names each one that the factory serves, with its version and parts.
- **A named purpose** for private records, in one header for every request. Each caller can see which purposes they may use. If the purpose is missing, the reply is the same for every record.
- **Somebody can always close uncertain work,** also when the consent that it relied on has ended.
- **Finding one's own operation** by its key. After a lost reply, a client keeps the key until it knows what happened.
- **Approval by a standing policy** is recorded with the policy and its version, and never shown as a person's answer.
- **Late withdrawal.** Work that has ended keeps its state. Nothing further that rests on the approval is sent.
- **Waiting times on any read,** so that a client knows when to look again.

There is no new route, state, reason or error code.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- [`factory-api-shape`](specs/factory-api-shape/spec.md) gains two requirements, and five of its requirements gain rules.

## Impact

- **The feature that builds the shape** includes these rules from the start, as the owner decided. If it writes its record formats first, they have to change again.
- **Every factory that accepts commands** adds the lookup by key and the rule for late withdrawal.
- **A factory with private records** makes sure that somebody can always close uncertain work, also after a consent ends.
- **A factory without private records or shared catalogues** says so with empty lists.
- **codeXfactory** would have these points on top of its [known gaps](../define-headless-api-shape/design.md#what-codexfactory-would-have-to-change) if it adopts the shape.

Adoption stays each domain's own choice.
