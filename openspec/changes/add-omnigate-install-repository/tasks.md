## 1. Review the proposal

- [ ] 1.1 Confirm that no existing install repository's boundary changes.
- [ ] 1.2 Confirm that the name `omniGate-Install` is free on GitHub on the day it is created.
- [ ] 1.3 When a pull request exists, generate the sequencing ledger row with its real number. Require `scripts/validate-sequenced-after.py . --ledger-diff` to pass. Add the `README.md` record.
- [ ] 1.4 Record the owner's decision on the exact revision.

## 2. Create the repository

- [ ] 2.1 Get the owner's go-ahead, then create the public repository with its boundary check first. Verify that the check refuses a change with a real-looking address, account and key.
- [ ] 2.2 Hand off the installer to a Speckit feature in that repository. Its entry condition is a released omniGate version.
- [ ] 2.3 Once the `omniGate` repository exists, make the [roadmap](../../../docs/omnigate-roadmap.md) one of its first files, with the source commit recorded. Then replace the copy here with a short page that links to it. Verify that every link to the old page still leads to the roadmap.

## 3. Verify the whole change

- [ ] 3.1 From a fresh checkout with no private access, create a test directory and install. Upgrade it, make an upgrade fail and return to the recorded versions. Verify that no setting was lost.
- [ ] 3.2 Install for two made-up clients. Verify that neither one's values appear in the shared repository or in the other's directory.
- [ ] 3.3 Install Opensoft's own omniGate from its private directory. Verify that the public repository holds none of its details.
- [ ] 3.4 Propose admission to the xFactory aggregation, if wanted, as its own reviewed change.
