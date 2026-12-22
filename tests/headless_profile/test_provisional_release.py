"""Reconstruct the approved opt-in package from Git, independently of its resolver."""

from functools import cache
from hashlib import sha256
import json
from pathlib import Path
import subprocess

import yaml

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = ROOT / "specs/050-headless-factory-profile/evidence"
PROPOSAL = "a3970691cb853dfd4c5f12741ae0bd4eba06c34b"
REVIEWED = "96d69ae851c39c306ecd26225d7c0e76d9b40631"
LANDED = "c2cc187ceb6b17f5733de22473480f633333db33"
RELEASE = "149a68990fe054b89def7ab92187e413d5a5b86a"
TREE = "e7f13b9ad23f9c27f131f83632cc96fa9838ed3b"
PACKAGE = "f43628df32c2f264da7cc4d250a977f423cb040583caff656d8029503fda5b62"
RELEASE_MANIFEST = "9f7c0fdbddf5a706cc4fb0967d97e4a3cb55b239cba8d562a4b82643b5289131"
# Freeze T043's source boundary independently of future pilot or bundle entries.
PATHS = (
    "scripts/headless_profile/",
    "scripts/apply-domain-starter.py",
    "scripts/check-headless-architecture.py",
    "scripts/validate-headless-profile.py",
    "scripts/validate-headless-evidence.py",
    "templates/headless-profile/",
    "tests/headless_profile/harness.py",
    "tests/headless_profile/fixtures/isolated/",
)


def git(*args):
    return subprocess.check_output(["git", "--no-replace-objects", *args], cwd=ROOT)


@cache
def inventory(revision):
    rows = git("ls-tree", "-rz", revision, "--", *PATHS).decode().split("\0")
    files = {}
    for row in filter(None, rows):
        metadata, path = row.split("\t", 1)
        mode, kind, blob = metadata.split()
        assert mode in {"100644", "100755"} and kind == "blob" and path not in files
        files[path] = sha256(git("cat-file", "blob", blob)).hexdigest()
    assert len(files) == 56
    return files


def test_approved_merge_and_package():
    parents = git("show", "-s", "--format=%P", LANDED).decode().split()
    assert parents == [PROPOSAL, REVIEWED]
    for commit in (REVIEWED, LANDED):
        assert git("rev-parse", commit + "^{tree}").decode().strip() == TREE
    files = inventory(LANDED)
    assert (
        files
        == inventory(REVIEWED)
        == inventory("7dbaa52387a3d6f7a4d01fdea3b7edf880cad72c")
    )
    encoded = json.dumps(files, sort_keys=True, separators=(",", ":")).encode()
    assert sha256(encoded).hexdigest() == PACKAGE
    assert PACKAGE in (EVIDENCE / "provisional-review.md").read_text()


def test_separate_published_release():
    # Compare the two immutable revisions, so a later release can deliberately opt in.
    assert not git("diff", "--name-only", PROPOSAL, LANDED, "--", "contracts")
    bundle = "contracts/manifest.yaml"
    index = "contracts/releases/contract-v4.9.digests.yaml"
    assert not git("diff", "--name-only", RELEASE, LANDED, "--", bundle, index)
    manifest = git("show", LANDED + ":" + bundle)
    assert sha256(manifest).hexdigest() == RELEASE_MANIFEST
    released = git("show", LANDED + ":" + index)
    assert (
        sha256(released).hexdigest()
        == "c9cdb204b53f435f5953b2839c3ae732e46957c21a7634e2c537f44e41e9c363"
    )
    entries = yaml.safe_load(released)
    assert (
        entries["bundle_tag"]
        == yaml.safe_load(manifest)["contract_bundle_version"]
        == "contract-v4.9"
    )
    paths = {entry["path"] for entry in entries["entries"]}
    assert len(paths) == len(entries["entries"]) == 363
    assert paths.isdisjoint(inventory(LANDED))


def test_readback_record_is_bound_to_the_landing():
    record = EVIDENCE / "provisional-release.md"
    text = record.read_text()
    assert record.relative_to(ROOT).as_posix() in (ROOT / "README.md").read_text()
    for value in (LANDED, PROPOSAL, REVIEWED, TREE, PACKAGE, RELEASE, RELEASE_MANIFEST):
        assert f"`{value}`" in text
    assert "beada7c5d5f7f83c3aa390c1bba22199af0966a585e383574dbbba9cb2965847" in text
    assert "d85a29af2050336dfc48f00af9ed8f0b9819621aba8afe7c7bdea0b91c9fdd32" in text
