# Tasks

## 1. Decision

- [x] 1.1 Have a separate reviewer compare this change with the [ratified standard](../standardize-headless-api-first-factories/proposal.md) and with codeXfactory's API. Fix what they find. (30 December 2026: one critical, seven high, ten medium and four low findings on the first draft, all addressed. The reviewer has not checked the fixes.)
- [x] 1.2 Record Brett Heap's four [owner decisions](design.md#owner-decisions) and approval of an exact revision under `review/`. Start nothing below before this. (30 December 2026, [record](review/ratification.md). Building needs a separate go-ahead.)
- [x] 1.3 When a pull request exists, add the `README.md` record and the sequencing ledger row with its real number. Require `scripts/validate-sequenced-after.py . --ledger-diff` to pass.

## 2. Hand off to one Spec Kit feature

- [ ] 2.1 Publish the contract document, record formats, base codes, reasons, states and examples. Verify that a read-only and a non-engineering example both fit, and that a bad domain code is refused.
- [ ] 2.2 Add a new edition of the profile declaration for the shape. Verify that edition 1 declarations give the same result as before.
- [ ] 2.3 Extend the shared check to factories other than its fixture. Verify that a second fixture passes, a faulty one fails, an untested case blocks, a managed target is refused, and a launcher can't reach credentials, the network or the verdict.
- [ ] 2.4 Add the shape to the opt-in starter. Verify that a second run keeps local changes and that domains without a declaration are unaffected.
- [ ] 2.5 Run the check on an isolated build of a real factory that serves the shape. This needs that factory's own approved change. Don't call the shape final before it passes.

## 3. Adoption, each under its own decision

- [ ] 3.1 Propose openXfactory's control API as a separate change on this shape, read-only routes first.
- [ ] 3.2 Give each domain owner the shape, the starter and a list of what they would need to change. Start with codeXfactory's [gaps](design.md#what-codexfactory-would-have-to-change). Record adoption or a reason for waiting.
