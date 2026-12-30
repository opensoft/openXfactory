# Evidence: Separate the shared contract tools

Recorded on 2026-12-30. "Before" is the code of `99d875a46`, the merge of the ratified change.

## Published releases (task 2.5, SC-001)

`validate-contract-release.py verify-commit --json` ran at the commit of every published release tag,
once with the old code and once with the new code. Output, error output and exit code were identical
for all **65** releases.

| Result, before and after | Releases |
| --- | --- |
| Pass (29) | v1.9, v1.43 to v1.47, v2.0 to v2.5, v3.0, v3.2 to v3.7, v4.0 to v4.9 |
| Fail (36) | v1.7, v1.8, v1.10 to v1.42, v3.1 |

The 36 failures are older than this change, and this change does not touch them. Each code version
ran in its own checkout: the release tools find moved contract members through the checkout they are
in, so they give wrong results for another checkout. The old code does the same.

The release list gains exactly the six files of the two new folders, from 363 to 369.

## Existing options (task 2.2, FR-006)

| Comparison | Runs | Result |
| --- | --- | --- |
| Both commands on synthetic repositories that pass, fail, or lack an inventory, a member or Git | 30 | Identical, apart from the four differences below |
| Both commands on this repository, with the new checks added and not added | 33 | Identical |
| `verify-commit`, `verify-tag` and `verify-promotion` on published commits, before and after | 5 | Identical |
| The Hermes command, each version on its own repository, before and after | 5 | Identical |
| `build`, each version on its own repository, before and after | 1 | 363 files before, 369 after |

The four differences:

- The release command's help, its message without arguments and its message for an unknown subcommand
  list the three new subcommands.
- When a release member is absent, the Hermes command ends with a traceback, before and after. Only
  the file names and line numbers in the traceback differ. The new subcommands report the same case
  as a finding with exit code 2.

## New subcommands (task 2.2, FR-005)

`tests/shared_contract_tools/test_release_command.py` runs the Hermes command and the release command
on the same repositories and compares the release and factory findings, as text and as JSON. It covers
passing and failing cases of all three checks, a missing way to find the factories, a malformed
mapping, an unavailable factory and a folder that is not a Git repository. It also proves that no
family code is loaded.

## Families run alone (task 2.3, SC-002)

| Family | Commands | Exceptions | Stand-ins |
| --- | --- | --- | --- |
| Memory gateway | 1 | 0 | 0 |
| Learning records | 4 | 0 | 0 |
| Omnigent | 2 | 0 | 0 |
| Avatar | 3 | 6 | 0 |
| Intent checks | 1 | 0 | 0 |
| Review councils | 1 | 0 | 1 |
| Hermes | 2 | 18 | 0 |

The list, with a reason for each exception, is
[`families.yaml`](../../tests/shared_contract_tools/families.yaml). The test takes 15 to 20 seconds
with 32 processors and about 45 seconds with four.

## Database tests (task 2.4, FR-010)

`scripts/run-hermes-runtime-postgres-tests.sh` ran on the final reader with the digest-pinned images.

| Version | Result | Time |
| --- | --- | --- |
| PostgreSQL 15 | Pass | 72 minutes |
| PostgreSQL 16 | Pass | 71 minutes |

The script wrote both result files. Against the old files, three values changed in each: the digest
of the list, the digest of the files and their number, from 78 to 79. The new list names
`scripts/contract_files/__init__.py` and `loader.py` in place of the old reader path.

## Independent review (task T009)

A reviewer who did not write the code checked it against the ratified change and found nothing that
blocks it. The eight points and what happened to them:

| Point | Result |
| --- | --- |
| The comparison of the published releases was not recorded yet | This file records it |
| A manifest comment misstated what `needed_by_families` means | Corrected |
| The boundary test missed family scripts reached by file path or started as a program | The test now reads the family list and also checks the files that are really loaded |
| The search for old names skipped the workflows | The workflows are searched too |
| A checker that failed the same way in both places passed the run-alone test | The run in the full repository must succeed |
| The new subcommands gave no JSON for a folder that is not a Git repository | They report it as a finding, as the Hermes command does |
| `hermes_runtime_validation` without `scripts.` in front can no longer be imported | The versioning policy says so |
| SonarCloud may count the moved lines as new code | To watch on the pull request |

Each test that was added or made stricter was shown to fail without its fix.

## Full test suite (SC-003)

Every test file except the PostgreSQL ones ran in its own process on the branch with `main` merged
in: 11,833 tests passed, 43 failed and one file could not be loaded. The ten files concerned also ran
on the old code on the same computer:

- 42 of the failures and the file that could not be loaded are the same there. Several need a tool
  that the computer does not have, such as `jq` or `openspec`.
- One, `test_release_mode_field_is_preserved_on_the_real_repository` for a realization, has a limit
  of 30 seconds. On both versions it takes about 26 seconds and passes when nothing else runs, and
  it can run out of time when the computer is busy.

The 15 skipped tests are the same on both versions, and this change adds none.
