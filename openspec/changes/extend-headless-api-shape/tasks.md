# Tasks

## 1. Decision

- [x] 1.1 Have a separate reviewer compare this change with the [ratified shape](../define-headless-api-shape/design.md) and the [headless standard](../standardize-headless-api-first-factories/proposal.md). Fix what they find.
- [x] 1.2 Record the owner's answers to the four [decisions](design.md#owner-decisions) and approval of an exact revision under `review/`. Start nothing below before this. (30 December 2026, [record](review/ratification.md).)
- [x] 1.3 When a pull request exists, add the `README.md` record and the sequencing ledger row with its real number. Require `scripts/validate-sequenced-after.py . --ledger-diff` to pass.

## 2. Add to the feature that builds the shape

- [ ] 2.1 Add these rules to the contract document, record formats and examples of [task 2.1](../define-headless-api-shape/tasks.md) of the shape. Verify that an example with private records and one with a shared catalogue both fit, and that a factory with neither needs only empty lists.
- [ ] 2.2 Add purposes, the lookup by key, late withdrawal and approval by a standing policy to the new edition of the declaration and to the shared check. Verify that a faulty fixture fails for each of them, that a missing purpose gives the same reply for a visible and a hidden record, and that uncertain work can still be closed after a consent ends.

## 3. Tell those who depend on it

- [ ] 3.1 Add these points to what each domain owner receives with the shape, starting with codeXfactory.
