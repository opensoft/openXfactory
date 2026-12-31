# Review and handoff

## 1. Review

- [x] 1.1 Get the owner's [decision](proposal.md#decided-by-the-owner) on changes to newly listed files between releases.
- [x] 1.2 Validate the packet with the pinned OpenSpec tool. When a pull request exists, add the `README.md` record and generate the sequencing ledger row with its real number.
- [x] 1.3 Record the [owner's decision](review/ratification.md) on the exact revision. Then tick task 2.2 of `move-contracts-to-components`. Change no code, schema or policy before then.

## 2. Build

A Speckit feature owns the detailed tasks. It starts from the tools in
`separate-shared-contract-tools`, and is done when all of these are true:

- [ ] 2.1 The schema accepts the [new fields](design.md#add-optional-fields-to-the-existing-list), and every published list gives the same schema result as before.
- [ ] 2.2 `build` writes a complete list, with the four files in openXdox and openDox at their real paths.
- [ ] 2.3 Tests with small sample repositories cover the cases that do not exist yet: a family in a component, a component reached through another, an old copy that matches and one that differs, an old checker, a dropped path, an old name after a breaking release, an older shared copy, a false claim of a copy, a tag message, and a repository that cannot be read.
- [ ] 2.4 The [sources file](design.md#take-whole-folders-not-a-list-of-groups) exists, has a schema and is in the code owners file. It names no family until the first move.
- [ ] 2.5 `verify-commit`, `verify-promotion` and `verify-tag` follow the new rules from the release that this lands in. Results for every published release are recorded before and after, and they match.
- [ ] 2.6 Checking a complete list takes no longer than checking today's list does now.
- [ ] 2.7 The nightly check reports a changed, a deleted and an unreadable file as the rules say, and gives the same report as before for today's list. Its checkout includes the component repositories.
- [ ] 2.8 The [policy sections](design.md#change-these-parts-of-the-policy), `contracts/README.md` and `AGENTS.md` match the new rules. When this change is archived, the purpose text of `release-surface-integrity` does too.

## 3. Release

- [ ] 3.1 Get the owner's approval for the release that this lands in.
- [ ] 3.2 Land the code, schema, policy, manifest, changelog and first complete list together, then publish the tag. The changelog says that the list has new fields and what a tool that reads it must change. It gives the old and new paths of the four files.
