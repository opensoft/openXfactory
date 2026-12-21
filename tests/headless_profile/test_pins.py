import copy
import subprocess
from pathlib import Path
import pytest

from scripts.headless_profile import pins
from scripts.headless_profile.document import Finding

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("case_id", ["K08"])
def test_scenario(case_id):
    assert pins.resolve(None, required=False, approved=None, withdrawn=set()) is None
    with pytest.raises(Finding, match="missing-declaration"):
        pins.resolve(None, required=True, approved=None, withdrawn=set())
    with pytest.raises(Finding, match="approval"):
        pins.resolve({"pilot": {}}, required=False, approved=None, withdrawn=set())


def test_verified_source():
    ref = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    manifest = pins.manifest(ROOT)
    approval = dict(
        commit=ref,
        manifest=pins.hash_manifest(manifest),
        owner="fixture-review",
        mode="pilot",
        release="e" * 40,
        release_manifest="1" * 64,
        release_tag="1.0.0",
    )
    selected = dict(
        source="pilot",
        release={"commit": "e" * 40, "manifest": "1" * 64, "tag": "1.0.0"},
        pilot={"commit": ref, "manifest": approval["manifest"]},
    )
    assert pins.resolve(selected, True, approval, set(), ROOT) == ref
    with pytest.raises(Finding, match="release-identity"):
        pins.resolve(selected, True, approval | {"release_tag": "2.0.0"}, set(), ROOT)
    with pytest.raises(Finding, match="withdrawn-release"):
        pins.resolve(selected, True, approval, {"1" * 64}, ROOT)
    for key in ("commit", "manifest"):
        bad = copy.deepcopy(selected)
        bad["pilot"][key] = "0" * len(bad["pilot"][key])
        with pytest.raises(Finding):
            pins.resolve(bad, True, approval, set(), ROOT)
    with pytest.raises(Finding, match="withdrawn"):
        pins.resolve(selected, True, approval, {next(iter(manifest.values()))}, ROOT)
    with pytest.raises(Finding):
        pins.resolve(selected, True, approval, None, ROOT)
    with pytest.raises(Finding):
        pins.resolve(selected, True, approval | {"release": "1" * 40}, set(), ROOT)
