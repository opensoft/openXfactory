## 1. Review the proposal

- [ ] 1.1 Confirm that no existing install repository's boundary changes.
- [x] 1.2 Confirm that the name `omniGate-Install` is free on GitHub on the day it is created.
- [x] 1.3 When a pull request exists, generate the sequencing ledger row with its real number. Require `scripts/validate-sequenced-after.py . --ledger-diff` to pass. Add the `README.md` record.
- [ ] 1.4 Record the owner's decision on the exact revision.

## 2. Create Opensoft's repository

- [x] 2.1 Get the owner's go-ahead, then create the private repository with an empty template and its check. Verify that the check refuses a key, a missing setting and an unknown setting.
- [ ] 2.2 Run that check on every pull request there.
- [ ] 2.3 Point Opensoft's tenant repository to one exact commit, in its own reviewed change. Verify that this alone changes nothing that is running.

## 3. Build the public install material

- [ ] 3.1 Hand off the installer, templates, checks and guides to a Speckit feature for omniGate-code. Its entry condition is the first release that offers the service. Then remove the template from Opensoft's `omniGate-Install`. Verify that only one template remains.
- [ ] 3.2 Add the check for real details to omniGate's public repositories. Verify that it refuses a change with a real-looking address, account and key.

## 4. Verify the whole change

- [ ] 4.1 From a fresh checkout with no private access, create a test `omniGate-Install` and install. Upgrade it, make an upgrade fail and return to the recorded versions. Verify that no setting was lost.
- [ ] 4.2 Install for two made-up clients. Verify that neither one's settings appear in the other's repository or in a public one.
- [ ] 4.3 Install Opensoft's own omniGate from its private repository. Change one setting, and verify that it takes effect only after the tenant repository moves to the new commit.
