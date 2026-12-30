# Feature 055 plan: find files after a Triad split

Status: draft
Kind: plan

Draft for owner review. It approves no split, code change or release.

## Summary

Make the scripts and tests work whether the specs and the code share one repository or sit in
two. Use folder shortcuts for most files. Add one small file finder for the few that cannot use a
shortcut. Finish this before any split, while everything is still in one repository.

Some files may move to a component first. The [destination map](destination-map.md) sorts them. Of
the 204 files below, up to 51 leave if the draft rule changes are ratified, some of them only at the
breaking release. At least 141 stay either way, and so do 12 of the 14 failing areas. Start with
those.

## The problem

Scripts find the root from their own location, then add a folder name such as `contracts/`. That
is relative, but it assumes one repository. After a split the same folder is at
`../spec/contracts/`.

Measured at `8669fb599`, by reading the syntax of all 763 Python files under `scripts/`, `tests/`
and `xfactory/`:

| What | Files | Places |
| --- | --- | --- |
| Join the root to any top-level folder | 390 | |
| Join their own root to a folder that would leave the code repository | 204 (57 scripts, 147 tests) | 389 |
| Of those 204, listed with a fingerprint in the current release | 23 (4 scripts, 19 tests) | |
| Scripts that are handed a root by their caller | 45 (20 are also in the 204) | 125 |

The count recognizes the usual names for a root, so a few files with unusual names may be missing.

## What was tested

Three scratch copies were compared: today's layout, a split with shortcuts, and a split without
them. A shortcut is a link in the code repository, such as `contracts` pointing to
`../spec/contracts`.

| Check | Split without shortcuts | Split with shortcuts |
| --- | --- | --- |
| 27 scripts that pass today | 2 pass | 25 pass |
| 54 test suites | 6 run, all broken | 40 give the same counts as today, 14 differ |

Limits of this test:

- The scratch copies had no submodules. 17 more scripts could not be judged, because they need a
  submodule or arguments.
- Of the 40 matching suites, 22 pass fully. The other 18 fail the same number of tests in both
  layouts, so a new failure could be hidden there.
- `tests/doc-health` and `tests/hermes_runtime_contracts` were not run.

Three kinds of code do not work with a shortcut:

1. **Code that refuses links.** `scripts/intent_compliance/input_io.py` does this for safety. That
   rule stays.
2. **Code that checks a file is inside the repository.** The avatar client validator follows the
   link, sees `../spec/` and reports an error.
3. **Code that asks Git about the specs.** Git does not look through a link, and the specs would
   have their own history. The packet, code surface and estate inventory checks look like this
   kind.

The first cause was confirmed in intent compliance. The second was confirmed in the avatar client,
factory MCP and consent areas. The grouping of the other areas in the steps below is a best guess
from the names of the failing tests. Confirm the cause of each one before changing it.

## Options

| | Shortcuts only | Finder everywhere | Shortcuts and a small finder |
| --- | --- | --- | --- |
| Files to change before the split | None | 141 to 204 | The failing areas, 12 to 14 suites |
| Fixes code that refuses links | No | Yes | Yes |
| Fixes Git questions | No | Only with extra work | Yes, in the areas that ask them |
| Main cost | 14 suites stay broken | A large change, mostly to files that already work | Two mechanisms to explain |

**Recommendation: shortcuts and a small finder.**

## Design

Add `scripts/repo_files.py` with two functions:

- `folder(name)` returns the real location of a top-level folder. Today that is `<root>/<name>`.
  In a Triad it accepts only the exact expected shortcut and returns the folder in the spec
  repository. Anything else is refused, with the command that fixes a missing checkout.
- `label(path)` returns the name used in reports, such as `contracts/manifest.yaml`. It is the
  same in both layouts. A path outside the project is refused.

A strict reader then opens the real path, so it never follows a link. A Git question runs inside
the repository that owns the folder. No setting, environment variable or search path is added.

Leave these alone:

- Files that already work with a shortcut.
- `scope_globs.py`, `frontmatter_strict.py`, `sequenced_after.py`, `validate-scope-globs.py` and
  `validate-openspec-cli-pin.py`. Other repositories hold exact copies, which would not have the
  finder beside them. If one must change, treat it as its own decision.
- Scripts that are handed a root, unless a test shows a failure.

## Steps

Each step is one pull request, and reverting it restores the previous behavior.

| Step | Work | Done when |
| --- | --- | --- |
| 1 | Add the finder with its first user, the factory MCP validator | Its report is identical to today's in one repository, and it passes in the test split. A wrong link, a missing folder and a path outside the project are each refused. |
| 2 | Convert the other staying areas that check locations: the consent tests and the OpenSpec CLI pin tests | The same tests pass in both layouts |
| 3 | Convert the areas that ask Git: packet references, former IDs, code surface, estate inventory, target release, pin registrations, proposal support, migration assurance and the review lane | The same tests pass in both layouts, and a file missing from Git is still caught |
| 4 | Convert the avatar client. Convert intent compliance in the same change as a contract release. Skip either one if it moves to a component first. | The no-links rule and its tests are unchanged, and the release check passes |
| 5 | Repeat the whole comparison with submodules, and include the two suites not run here | No script or suite differs between the layouts |

Several files in steps 3 and 4 are governed, including `scripts/code_surface.py`,
`scripts/former_id_arrival.py` and `scripts/intent_compliance/`. They need the normal owner review.
Add no skipped tests, because the required test run checks the exact number.

Steps 1 to 3 change no contract. Handle intent compliance with the next planned release. Do not
cut one just for this.

## What this does not solve

- **Factories that use openXfactory.** They run `scripts/...` from a pinned checkout, and at least
  one also requires `contracts/schemas/` beside it. After a split they need the main repository
  with both parts, and the path becomes `code/scripts/...`. That belongs to the split plan.
- **A code repository checked out alone.** Its shortcuts point to nothing. The finder gives a clear
  error, but the specs are still needed.
- **Workflows, shell scripts and links between documents.** They name folders directly and need
  their own list.
- **Git on Windows.** It can write a link as a small text file unless links are turned on. Check
  this before the split if anyone uses a native Windows checkout.

## Stop and rethink if

- Step 5 finds many more areas that fail. Converting more files may then be simpler than keeping
  shortcuts.
- The Triad tool refuses links that lead out of the code repository. This has not been tested.
- The owner decides against a split. Step 1 then has no purpose, so do not start before that
  decision.
- A group in the destination map moves to a component. Remove it from these steps and fix its paths
  as part of its move.
