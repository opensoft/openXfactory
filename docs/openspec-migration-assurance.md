# OpenSpec migration assurance

Status: draft

Use [feature 053](../specs/053-openspec-migration-assurance/spec.md) before changing the corpus for an upgrade and again on each proposed batch. This optional shared diagnostic produces review evidence without editing the target checkout, approving a PR or changing the active CLI.

## Inputs and trust

Run from a trusted openXfactory checkout with its Python requirements, Git, npm and Node versions supported by both CLIs. Use a read-only target mount and an isolated runner with a warm, verified cache when available. The installer checks package integrity and the dependency lock. Review the candidate manifest and lock independently before selection. Keep them outside the target checkout. Select a distinct exact version with the same governance policy and dispositions. The verifier applies its size, permission, link and read-stability checks to both input pairs before installation. Installation and shared validation use private copies of those exact manifest and lock bytes. The comparison rechecks the selected files at completion. Both the strict YAML parser and the pinned validator must agree that policy is unchanged, including citation text. Separate changes to policy or consumers require their own review.

Supply two commits present in the target repository with its real origin configured. Record full object IDs for reproducibility. The tool reads Git objects without running checkout filters or touching local modifications. It considers all tracked paths, including workflow and template changes, file modes and submodule pointers. Check submodule contents at their own commits. Untracked files and ignored local configuration are outside the comparison.

## Run the check

Choose a fresh private evidence directory outside the checkouts. The candidate selector applies only to this invocation. The baseline always comes from openXfactory's checked-in contract. Replace the shell variables with the approved inputs for this upgrade.

```bash
XFACTORY_OPENSPEC_PIN_PATH="$candidate" python3 scripts/assure-openspec-migration.py compare \
  --repo "$factory" --before "$old_commit" --after "$proposed_commit" \
  --candidate-pin "$candidate" --behavior "$vectors" --output "$evidence"
```

For a diagnostic without behavioral results, omit `--behavior`. This leaves a review hold. Keep the original logs from the domain's own test harness. Bind the following JSON document to both resolved commit IDs. Include at least one positive and one negative case with exact expected and observed string verdicts.

```json
{
  "before": "<full original commit>",
  "after": "<full proposed commit>",
  "cases": {
    "valid proposal": {"kind":"positive","expected":"allow","before":"allow","after":"allow"},
    "missing human approval": {"kind":"negative","expected":"deny","before":"deny","after":"deny"}
  }
}
```

The comparison verifies supplied results. It does not execute arbitrary domain code or authenticate the producer. Run the native suite independently on both commits. Include denied actions, thresholds, scope, privileges, exception handling and recovery as applicable.

## Read the evidence

| Exit | Report | Next action |
| --- | --- | --- |
| 0 | CHECKED | Technical checks agree. Continue independent review and the release process. |
| 1 | REVIEW | Inspect every listed difference or missing proof. Keep promotion on hold. |
| 1 | BLOCKED | Resolve objective failures and regenerate evidence. |
| 2 | Incomplete or invalid run | Discard the verdict, diagnose the error and use a fresh output path. |

- Start with `SUMMARY.md` and `report.json`. The report always sets `release_authorized` to false. Verify the exact commits, command hashes, manifests, lock digests, domain vectors and reported CLI versions.
- Compare `original.json` and `revised.json` for the complete tracked inventories. Structural checks reject missing requirements or scenarios, changed history, supporting files, existing decisions, mode changes, task-state changes and protected files. Inspect decision-bearing README entries in every section and the full task rulings in the diff. Deferred `[~]` work retains its identity and ownership. Only the original proposal can establish draft authority for an existing packet. Moving a citation outside the lifecycle header window changes the effective approval record. Only a direct top-level alias projection of existing draft metadata is eligible for review. The feature 052 reader rejects duplicates and conflicting spellings. No packet is rewritten.
- Use `trace.json` and `changes.diff` to verify every original obligation in both directions. Identities use path, requirement title and scenario title. Reused names within a scope or lost titles block automatic matching. A split or rename needs a reviewed crosswalk and a separately governed correction. Inspect text outside headings, examples and new obligations too. Signal counts flag some modality, actor and quantity changes. They cannot prove semantic equivalence. Every changed spec requires independent domain review even when counts agree.
- The four `validation/` runs compare original and revised bytes on the current and candidate CLIs. Raw strict findings stay distinct from the shared pinned gate. Each strict run must cover every expected change and spec exactly once. Missing, skipped, empty or substituted results and hidden or misplaced spec paths block the comparison. Strict success permits only informational issues. An error, a warning or an unrecognized issue level on a successful item invalidates the run. The shared validator records its return value and the unique disposable repository in the last line of its output. An exit of 0 or 1 without a matching completion record leaves the run incomplete. Only a completed shared gate exit of 1 paired with a raw strict failure on the original candidate is expected. A refusal (exit 2) always blocks. The revised candidate must pass strict checks. Review accepted baseline exceptions and run the actual consumer's declared gate separately.
- Both selectors must identify the same regular manifest outside the target checkout. A symlink at the manifest or lock file is refused. Raw and shared checks run on separate disposable copies. Inspect any input drift before trusting later rehearsals.
- Each active change gets its own fresh copies under the original baseline, revised baseline and revised candidate where present. Check `archives/` for refusals, post-archive validation, packet drift, unrelated history changes and canonical diffs. Check the `archived_as` destination and the executable modes of preserved files. Previously dated change IDs keep their name. For undated IDs the folder must match the local date at invocation or completion, including a midnight rollover. A post-archive strict failure on the original requires review. Failures on either revised run block. Blank-line differences still need review. Bare CLI rehearsals do not replace the governed archive wrapper or supporting-document and retention checks.
- Check bundle integrity with `python3 scripts/assure-openspec-migration.py verify "$evidence"`. A zero exit here indicates intact files only. Retain the digest of `checksums.json` separately with the review record. Local checksums alone do not authenticate authorship.

## Release boundary

Before adoption, require independent domain review, complete native regression and rollback evidence, hosted checks on the proposed heads, disposition reconciliation and an explicit human decision. Record the exact manifest, lock and source revisions for rollback. Never modify an old approval, loosen a validator, or move an existing tag to satisfy the comparison. The runner never writes a replacement pin or applies its diff.

Run the local regression suite with `python3 -m pytest -q tests/migration_assurance`. The repository's normal pytest discovery includes this directory. Rehearse the actual candidate separately before each release.
