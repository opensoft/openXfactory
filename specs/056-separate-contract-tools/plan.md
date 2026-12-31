# Implementation Plan: Separate the shared contract tools

**Branch**: `056-separate-contract-tools` | **Date**: 2026-12-30 | **Spec**: [spec.md](spec.md)

## Summary

Move four modules out of the Hermes package into two folders, keep the old names as aliases, give
the release command the three checks that only the Hermes command has, register 15 shared files, and
prove with a test that each contract family's checkers run without the rest of the repository.

## Technical Context

**Language**: Python 3, with the packages in `requirements/hermes-runtime-contracts.lock`

**Testing**: pytest. The database tests need Docker and run apart from the required suite.

**Constraints**: No new package. No new skipped test, because the required suite pins the number.
The run-alone test must stay under a minute on a development computer.

## Constitution Check

The change is ratified, moves no contract meaning and weakens no check. Six files join the release
list, and none leaves it.

## Decisions

### Old names

Each old file sets `sys.modules[__name__]` to the new module and gives a `FutureWarning` with
`stacklevel=2`, so the warning points at the code that imports it.

The test that refuses old names reads every tracked Python file and shell script. It looks for the
dotted name and the file path as text, comments included, and for each import form that does not
spell the name out. Comments that point at the old files move to the new paths with the code, since
their line numbers stay right there.

### New subcommands

| Subcommand | Same as in the Hermes command |
| --- | --- |
| `verify-candidate` | `--require-candidate`, without the Hermes contract checks |
| `verify-realization` | `--require-realization`, without the Hermes contract checks |
| `verify-factories` | `--domain-repo` or `--domain-repo-root` alone |

All three take `--domain-repo REPO=CHECKOUT` (repeatable), `--domain-repo-root` and `--json`. The
first two also check the supported factories, and stop with exit code 2 without a way to find them.
That way nobody can swap the stronger check for a weaker one by changing commands.

The logic moves from the Hermes command into `release.py` and `domain_regression.py`, and both
commands call it. It does not get a file of its own, because the approved text counts six files.

### Release list

The two folders join the list like the Hermes package does today: every Python file that exists at
the commit. No version floor is needed, since no published release contains the folders.

### Registration

The 15 entries use the shape that exists for tools. A new field, `needed_by_families`, names the
families, using the names in the run-alone list. A test compares the field with the files that each
family really needs.

### Run-alone test

`tests/shared_contract_tools/families.yaml` lists for each family its files (a folder ends in `/`),
its commands, its exceptions and its stand-ins. The test builds one folder per family from tracked
files, runs each command there and in the full repository, replaces folder names, and compares
output and exit code. For each exception it runs once more without that file and expects a
difference. Runs go in parallel.

## Governed invariants

- `tests/hermes_runtime_contracts/postgres/evidence/` — recorded database results. Only the
  existing script writes them.
- `tests/shared_contract_tools/families.yaml` — names each family's files. An exception added here
  is a debt that the family's move must settle.

## Project Structure

```text
scripts/contract_files/            __init__.py, loader.py, content.py
scripts/contract_release/          __init__.py, release.py, domain_regression.py
scripts/hermes_runtime_validation/ the same four names, now aliases
tests/shared_contract_tools/       old names, boundaries, release command, run-alone
specs/056-separate-contract-tools/ this feature and its evidence
```

## Order

The separation comes first. The release command and the registration follow, side by side, because
they touch different files. The database tests run last, on the final code: an edit of a file in
their list makes the results out of date again.
