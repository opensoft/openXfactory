# Tasks

## 1. Establish the candidate

- [ ] 1.1 Obtain release-owner approval for scope and compatibility. Check current policy, manifest, previous annotated tag and any pending release obligations.
- [ ] 1.2 Reproduce the six negative controls on a disposable baseline and compare the reader-only and combined variants. Keep the reviewed implementation and timeout changes independently reversible.
- [ ] 1.3 Prove exact empty and single-record behavior, malformed output refusal before blob access, commit and store rechecks after a warm read, and preservation of existing finding codes.
- [ ] 1.4 Re-run the timed CLI checks without changing their limits. Record runner conditions and require byte-identical valid inventories only for identical inputs. Different validator bytes must change their own digests. Reassess release classification for any change affecting conformant consumers.
- [ ] 1.5 After a successful read, simulate `TimeoutExpired` separately during a tree listing and a blob read. Require a dependency failure without a cached answer. Prove the test fails with the distinction deliberately removed.
- [ ] 1.6 When the planning PR exists, use its real number with `validate-sequenced-after.py . --seed-ledger --moved-by`. Inspect only the expected row change. Require the target-release, sequencing and ledger-diff gates to pass before landing.

## 2. Serialize and verify

- [ ] 2.1 Refresh published main and all release tags. Rebase at the serialized integration point and verify the next available compatible number across inventories, pending cuts and published tags. Stop on collisions or unpaid publication obligations.
- [ ] 2.2 Update the manifest and matching changelog heading. In a clean checkout run `scripts/validate-contract-release.py build --tag <tag> --output contracts/releases/<tag>.digests.yaml` on the proposed files. Record working-tree bytes and executable bits. Assemble the validator changes, tests, release metadata and fresh inventory in one candidate commit.
- [ ] 2.3 Verify historical inventory immutability and closed membership, byte ordering, raw blob digests and modes. Run `verify-commit --commit <sha>` on the committed candidate and `release-tag-gate`. Record the new tag as owed.
- [ ] 2.4 Resolve every supported domain from the versioned regression inventory with exact commit, stack path, blob digest and expected pin. Require all five current mappings and check the declared exclusion. Refuse missing inputs.
- [ ] 2.5 Run strict Hermes validation with `--require-candidate` and the exact mappings, the full release and regression suites, and the governed 1.12.0 entrypoint. Record actual CI and obtain independent review against the unchanged candidate.

## 3. Controlled publication

- [ ] 3.1 Obtain explicit promotion authority and land the reviewed commit on published main. If the commit changes, repeat all candidate checks and independent review on the replacement before proceeding.
- [ ] 3.2 Verify published ancestry, run `verify-promotion` and independently recheck tag availability. Obtain explicit permission from the release owner to publish, then publish the matching annotated tag on the exact reviewed commit.
- [ ] 3.3 From an independently refreshed checkout compare the peeled tag with the reviewed commit, run `verify-tag` and strict Hermes `--require-realization` with the exact domain mappings. Retain the immutable receipts and verify the tag obligation is discharged.
- [ ] 3.4 Document rollback to the previous consumer pin where still compatible. Require a separately reviewed corrective successor for any published defect. Record the outcome without upgrading consumers.
- [ ] 3.5 Before archive, replace `deferred-allocation` with the literal release observed. Cite its release surface and publication evidence. Recheck the release-axis declaration and sequencing ledger.
