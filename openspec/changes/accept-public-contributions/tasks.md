## 1. Review the proposal

- [ ] 1.1 Confirm that no requirement here conflicts with the [ratified review lane](../add-substantive-review-lane/specs/roles-authority-model/spec.md), with its reviewers' owner in codexFactory.
- [ ] 1.2 When a pull request exists, generate the sequencing ledger row with its real number. Require `scripts/validate-sequenced-after.py . --ledger-diff` to pass. Add the `README.md` record.
- [ ] 1.3 Record the owner's decision on the exact revision. Change no workflow or setting before then.

## 2. Hand off to Speckit

- [ ] 2.1 Give one Speckit feature the required checks, the contributor guide and the decision record. Link its plan here. Its entry condition is the ratification in 1.3.
- [ ] 2.2 Require that feature to list every required check and show which ones need a stored key today.
- [ ] 2.3 Require proof that each split check still runs the same tests for every other pull request.

## 3. Owner and administrator actions

- [ ] 3.1 Agree the starting limits for size and number of open pull requests.
- [ ] 3.2 Have an administrator set GitHub Actions to hold test runs from all outside contributors. Read the setting back and record it.
- [ ] 3.3 Confirm with codexFactory how a review is requested for an outside pull request, and that its reviewers hold no keys while reading one.

## 4. Verify the whole change

- [ ] 4.1 From a test account's fork, take one harmless pull request through to the owner's decision. Verify that no contributed code ran before the review and that every required check passed.
- [ ] 4.2 From the same fork, try each bad case: a push after the review, text that instructs the reviewer, an edited workflow, an edited protected list, a search for keys, and a pull request over the limits. Verify the result each scenario requires.
- [ ] 4.3 Leave a passing pull request without an owner's decision. Verify that it does not merge.
- [ ] 4.4 Verify that a normal pull request from someone with write access works as before.
