# Local verification

From the parent checkout with its locked Python dependencies installed, run

```sh
git submodule update --init --recursive -- components
python3 -B scripts/verify-factory-components.py
python3 -B -m pytest -q tests/component_assembly tests/doc-health/test_pin_shape_adapter.py \
  tests/doc-health/test_tag_hygiene_pinned_targets.py
python3 -B scripts/validate-manifest-digests.py
```

For an upgrade, review the child assembly first. Change its gitlink and
complete selection pin together. Repeat the checks in a clean checkout.
Revert the entire adoption commit and synchronize submodules for a file-only
rollback. When reverting the first admission, verify that its mount and
pin disappear from the tracked tree and use the previous revision's checks.
Do not rewrite tags or discard local changes.
