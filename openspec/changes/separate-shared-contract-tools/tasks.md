# Review and handoff

## 1. Review

- [x] 1.1 Get the owner's [decision](proposal.md#decided-by-the-owner) on when the supported factories list moves.
- [x] 1.2 Confirm the two folder names and the list of files to register.
- [x] 1.3 Validate the packet with the pinned OpenSpec tool. When a pull request exists, add the `README.md` record and generate the sequencing ledger row with its real number.
- [x] 1.4 Record the [owner's decision](review/ratification.md) on the exact revision. Then tick task 2.1 of `move-contracts-to-components` and note there when the supported factories list will be separated. Change no code before then.

## 2. Build

A Speckit feature owns the detailed tasks. It is done when all of these are true:

- [ ] 2.1 The reader and the release tools are in their own folders. The old names return the same modules with a warning, and a test refuses any other use of them in Python files and shell scripts. The test of the old names is its only exception.
- [ ] 2.2 The release command checks a candidate, a realized release and the supported factories without loading Hermes code, and gives the same findings as the Hermes command for a passing and a failing case. Existing options give the same output as before.
- [ ] 2.3 Every file in the [design's table](design.md#register-these-files) has a manifest entry with a digest and the families that need it. The run-alone test covers all seven families. One tracked file beside the test lists each family's files, the exceptions for avatar and Hermes, and the stand-in for the review councils.
- [ ] 2.4 The database tests have run on PostgreSQL 15 and 16 with the reader's new path in their file list, and their new results are committed.
- [ ] 2.5 The results for every published release are recorded before and after, and they match.
- [ ] 2.6 These documents match the new state:
  - `AGENTS.md`: the new folders, the newly registered files, and the line that says the manifest moves only with a release. The policy allows digest updates between releases.
  - `contracts/README.md`: the new folders and the signed chain digests.
  - `contracts/hermes-runtime/README.md` and `docs/contract-versioning-policy.md`: the new paths, the release command's options and the deprecation entry.
  - `contracts/manifest.yaml`: the comment that names the old release tool path, and who may copy `validate-domain-factory.py`.

## 3. Release

- [ ] 3.1 Get the owner's approval for the release that this lands in and for the planned removal of the old names.
- [ ] 3.2 Land the code, the manifest, the changelog and the release inventory together, then publish the tag. The changelog names the old names, the new ones and the planned removal.
