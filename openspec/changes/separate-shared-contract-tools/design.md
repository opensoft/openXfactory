# Separating the shared contract tools

## Context

Measured at `f80704364`:

| Part of the Hermes package | Used by |
| --- | --- |
| `loader.py`, the strict YAML reader | The review council checker and the Hermes code |
| `content.py`, the exact Git reader | The intent checker, the release tool and the Hermes code |
| `release.py`, the release tool | The release command, the Hermes command, and tests |
| `domain_regression.py`, the supported factories check | The Hermes command and its test |

The reader and the release tools import no Hermes code. Only their place ties them to Hermes.

## Goals / Non-Goals

After this change, a component can copy the reader without the Hermes code, and a release can be
checked without that code. This change moves no contract, changes no result and does not change
which contracts a release covers.

## Decisions

### Two folders, because one gets copied

| Folder | Holds | Copied to components |
| --- | --- | --- |
| `scripts/contract_files/` | `loader.py`, `content.py` | Yes |
| `scripts/contract_release/` | `release.py`, `domain_regression.py` | No |

File names, function names and error codes stay the same. Some codes start with letters that refer
to Hermes, but tests and records use them.

### Old names return the same code

Each old file becomes a few lines that hand over the new module itself. An error raised through one
name is then caught through the other, and tests that replace a function keep working. A second copy
would break both.

An old name gives a `FutureWarning`, because Python hides ordinary deprecation warnings in most
programs. The versioning policy's list of deprecations gets an entry with the new name and the
planned removal, and so does the changelog. The policy speaks of fields and shapes, not Python
names, so this follows its intent rather than its letter.

Two unusual uses stop working: loading the old file by its path, and importing the package with only
`scripts/` on the search path. A search of the other projects on the author's computer found
neither.

### Run the database tests again

The recorded PostgreSQL results store the digest of every file they depend on, and the strict reader
is one of them. The list of those files needs the new path. Otherwise the results would cover the
few lines left at the old path and no longer cover the reader. The existing script then makes new
results for PostgreSQL 15 and 16.

The alternative keeps a full copy of the reader at the old path, checked to be identical. It avoids
the database run but leaves two copies to maintain, and the Hermes move would need the run anyway.

### Leave the supported factories list for later

The list, its schema and its three failing examples stay under `contracts/hermes-runtime/` for now.
Moving them today would leave two copies until the breaking release, longer than for any other file,
because Hermes moves last. It would also collide with the open draft that edits the list.

The rules block the Hermes move until four ties are cut, in a change of its own:

- The schema takes five definitions from a Hermes file.
- The Hermes contract index lists the schema.
- The Hermes example index runs the list and its failing examples as test cases, and holds their
  expected errors.
- The test of the check imports Hermes code.

### Register these files

Each family's checkers ran in an empty folder with only the family's own files, the shared contracts
that already have a digest, and these files. No other family's files were present.

| Shared file | Needed by | Manifest today |
| --- | --- | --- |
| `scripts/contract_files/` (three files) | Review councils, intent checks, Hermes | New |
| `scripts/validate-domain-ontology.py` | Memory gateway | No entry |
| `scripts/test-semantic-context.py` | Memory gateway: its fixture list names this test, and the checker requires it to exist | No entry |
| `contracts/domain-ontology/examples/pilots/medx/package.yaml` | Memory gateway: two examples pin it | No entry |
| `contracts/domain-ontology/examples/negative/binding-package-mismatch.yaml` | Memory gateway: its fixture list names it | No entry |
| `contracts/domain-ontology/core/sources.yaml` | Omnigent, only in its test script | No entry |
| `scripts/ontology-compile-context.py` | Omnigent, only in its test script | No entry |
| `scripts/standards_body_registry.py` | Omnigent | No entry |
| `contracts/policies/standards-bodies.yaml` | Omnigent | No entry |
| `scripts/signed_execution_chain/`: `__init__.py`, `canonical.py`, `ed25519.py` | Review councils (the last one only in tests) | No entry |
| `scripts/validate-domain-factory.py` | Review councils, for its secret check; Hermes tests | No digest |

Two entries need an explanation where they are registered. The entry for `validate-domain-factory.py`
says that copying it breaks the rules. That stays true for domain factories, but a component may copy
it. The contracts README says that the signed chain code has no digest per file, which changes for
three files.

`scripts/__init__.py` is empty, so a component creates its own. The council checker also finds
openXmind through `scripts/factory_components.py`, which it will not need inside openXmind. The
trial used a small stand-in for that lookup, and the test will too.

`scripts/test-semantic-context.py` tests the ontology, which stays here. It needs 11 more ontology
examples to run, so it keeps running in openXfactory only. The component's copy is there because the
gateway's fixture list names it, and a move may not change that list.

These entries record what a component may copy. They do not add a file to the release list. Only the
two new folders join it, because their files are release members today.

### What each family needs beyond that

"Same" means the same output and exit code as in the full repository.

| Family | Its checkers alone | Left for the family's own move |
| --- | --- | --- |
| Memory gateway | Same | One test covers openDox code, so it stays here or moves elsewhere |
| Learning records | Same | Nothing found |
| Omnigent | Same | Nothing found |
| Intent checks | Same, and 275 tests pass | `test_release_boundary.py` tests the release tool, so it stays |
| Review councils | Same with the stand-in, and 1,083 tests pass | 13 tests cover openXfactory's workflow files, so they stay |
| Avatar | Two of three differ | See below |
| Hermes | Its main checker fails | See below |

**Avatar** reads five things outside its own files: `templates/ui/avatar-first.yaml`,
`docs/sops/avatar-internal-live-kill-switch.md`, an archived evidence folder, openXfactory's
manifest, and the test helper `tests/hermeticity.py`. With those present, its checkers and 527 tests
pass. Without the evidence folder and the manifest the checkers still pass, but skip checks and say
so in their notes. That is why the test compares output. Whether each of the five moves, stays or is
replaced is a question for the avatar move.

**Hermes** needs a Git repository and more files. With them, its main checker passes with the same
output. Its move comes last in the
[order of moves](../../../specs/055-shared-file-finder/destination-map.md) and must settle:

- four archived specs, one learning record schema and the migration script;
- the openDox and openXdox files that it finds through `scripts/carved_reach.py`;
- the job envelope, job event and job run schemas, which its tests read. The ratified rules keep them
  here as shared contracts, but their manifest entries name another project as the owner;
- the domain factory starter, seven examples from other folders and the intent code, which its tests
  use;
- the options of its command that need the release tools, which are not copied to components.

### Land it with a release

The move edits files that the current release lists. So it lands in the same pull request as a
release cut, or in one that is already planned. No proposal may reserve the number.

## What the trial showed

The separation was built in a scratch copy of `f80704364` and compared with an unchanged copy:

- `verify-commit` gave identical output for all 65 published releases. `verify-tag` was compared once
  on a passing case and `verify-promotion` once on a failing case. Both matched.
- The reader worked with no other openXfactory file present, apart from the empty `scripts/__init__.py`.
- The council and intent commands gave identical output.
- The release list gained exactly the six files in the two new folders.
- Two test files needed the new paths. After that, the suites for the contracts, the release tool and
  the manifest gave the same results in both copies. One test fails in both on the author's computer,
  because it runs into its 30-second limit.

It did not show everything:

- **The real database tests have not been run.** The Hermes command failed until their recorded
  results were replaced. The trial used made-up results to test everything else.
- **The new options of the release command do not exist yet.** The functions behind them loaded no
  Hermes code. In the scratch copies, both versions stopped at the same missing repository, so a
  passing run was not compared.
- **The warning in the old names was not tried.**
- **The families ran alone with the reader at its old path.** The trial with the new folders
  registered seven of the files.
- **Most code still used the old names.** About two dozen files need the new ones.

## Not included

- **Which files a release covers.** The release tool still reads two Hermes index files to build its
  list. The [release rules change](../move-contracts-to-components/tasks.md) decides that.
- **The tests of the reader and the release tool.** The Hermes evidence register names them by path,
  so they stay until the Hermes move.
- **An older fault in the release tool.** At their own commits, 36 of the 65 published releases do
  not pass with today's tool. In 33 of them the cause is one validator that was added to the list
  without a starting release. This change keeps those results as they are, so that before and after
  can be compared. The fix is a separate change.

## Risks / Trade-offs

- **It waits for a release.** Until then the shared files cannot be copied.
- **More upkeep.** A digest must be updated with every edit of a registered file. One of the busiest,
  `canonical.py`, changed five times since September.
- **Old names can hide missed updates.** A test must fail if openXfactory code still uses them. It
  must also search shell scripts, because one of them contains Python that imports the reader.
