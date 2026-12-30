## 1. Review the proposal

- [x] 1.1 Review the [requirements](specs/credential-contracts/spec.md) with the owners of the worker lanes, openBot and enrollment. Confirm that no existing lane has to change. The owner agreed for all three on December 29, 2026.
- [x] 1.2 Check that the [trial requirement](specs/credential-contracts/spec.md) still matches the owner's [answer](proposal.md#settled-questions). Verify that each trial has its own approval, naming the machine, the key reference and the end date. Checked on December 29, 2026. It matches.
- [x] 1.3 Compare the modified requirement with the released one again. Confirm that all released text and scenarios are still there. Compared again on December 29, 2026 with the main branch at `8669fb599`. Nothing is missing.
- [x] 1.4 When a PR exists, generate its sequencing ledger rows with the real PR number, inspect the diff and require `scripts/validate-sequenced-after.py . --ledger-diff` to pass. Add the `README.md` record. Verify strict validation with the pinned CLI on that revision.
- [ ] 1.5 Record the owner's decision on that exact revision.

## 2. Update the guidance

- [ ] 2.1 Add a short section to the [credential access model](../../../docs/credential-access-model.md) with both choices, the trial and its end. Check its core rule and design rules against the new text.
- [ ] 2.2 Ask the openBot owner to open the matching change there. It covers the fetch, the memory-only key, the record of each call, the refusals and the trial's end date. Link it here.
- [ ] 2.3 Update the dependency in the [Foundry draft](../define-foundry-orchestration/design.md#dependencies-on-other-decisions) with the decision.
