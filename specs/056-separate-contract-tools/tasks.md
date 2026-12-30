# Tasks: Separate the shared contract tools

**Input**: [spec.md](spec.md), [plan.md](plan.md) and the ratified
[change](../../openspec/changes/separate-shared-contract-tools/tasks.md)

## US1 · Use the reader without the Hermes code

- [x] T001 [US1] [O] Move the four modules, turn the old files into aliases, add the two folders to the release list, put the reader's new path in the database file list, and change every user to the new names (FR-001, FR-002, FR-003, FR-007, FR-010) — files: `scripts/`, `tests/`, `contracts/hermes-runtime/fixtures/index.yaml` — verify: `python3 -m pytest -q -m "not postgres" tests/hermes_runtime_contracts/test_release_inventory.py tests/hermes_runtime_contracts/test_domain_regression.py tests/hermes_runtime_contracts/test_content_resolution.py`
- [x] T002 [US1] [O] Test the old names, the import boundary and the reader on its own (FR-002, FR-003, FR-004) — files: `tests/shared_contract_tools/` — verify: `python3 -m pytest -q tests/shared_contract_tools/test_old_names.py tests/shared_contract_tools/test_boundaries.py`

## US2 · Check a release without the Hermes code

- [x] T003 [US2] [O] Add the three subcommands and let the Hermes command call the same code (FR-005, FR-006) — files: `scripts/contract_release/`, `scripts/validate-contract-release.py`, `scripts/validate-hermes-runtime-contracts.py`, `tests/shared_contract_tools/test_release_command.py` — verify: `python3 -m pytest -q tests/shared_contract_tools/test_release_command.py`

## US3 · Find a missing shared file before a move

- [x] T004 [US3] [O] Register the 15 shared files (FR-008) — files: `contracts/manifest.yaml` — verify: `python3 scripts/validate-manifest-digests.py`
- [x] T005 [US3] [O] List the seven families and run their checkers alone (FR-008, FR-009) — files: `tests/shared_contract_tools/` — verify: `python3 -m pytest -q tests/shared_contract_tools/test_run_alone.py`

## US4 · Trust the recorded results

- [x] T006 [US4] [O] Compare `verify-commit` for every published release before and after, and the output of the existing options (FR-006, SC-001) — files: `specs/056-separate-contract-tools/evidence.md`
- [x] T007 [US4] [O] Run the database tests on PostgreSQL 15 and 16 on the final code (FR-010) — files: `tests/hermes_runtime_contracts/postgres/evidence/` — verify: `python3 scripts/validate-hermes-runtime-contracts.py --strict`

## Finish

- [x] T008 [O] Update the documents named in the ratified change (FR-011) — files: `AGENTS.md`, `contracts/README.md`, `contracts/hermes-runtime/README.md`, `contracts/manifest.yaml`, `docs/contract-versioning-policy.md`
- [x] T010 [O] Add the four contract files that this change edits to the exact list of allowed contract changes. Every other edit still fails — files: `tests/headless_profile/test_provisional_candidate.py` — verify: `python3 -m pytest -q tests/headless_profile/test_provisional_candidate.py::test_candidate_bytes`
- [x] T009 [O] Run the required checks, get an independent review and record the results — files: `specs/056-separate-contract-tools/evidence.md`, `openspec/changes/separate-shared-contract-tools/tasks.md`

T001 comes first and T002 follows it. T003 can run beside T004 and T005. T006 and T007 need the
final code. The pull request stays a draft: landing it needs the owner's approval of a release.
