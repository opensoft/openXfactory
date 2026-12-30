"""Install the separate pilot source for one job, then return to the four-check pack."""

import hashlib
import json
from pathlib import Path
import shutil
import subprocess

import pytest

from scripts.headless_profile import pins, pack
from scripts.headless_profile.document import DATA, Finding

ROOT = Path(__file__).resolve().parents[2]
RECORD = ROOT / "specs/050-headless-factory-profile/evidence/provisional-review.md"
BASE = "f3ce88b6a334ee96123ebff00b8f903e8986e0ad"
PILOT_MERGE = "c2cc187ceb6b17f5733de22473480f633333db33"


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def test_candidate_bytes(tmp_path):
    record = RECORD.read_text()
    manifest = pins.manifest(ROOT)
    assert manifest == pins.manifest(ROOT)
    # The review qualifies the original 56 files only. Component-backed
    # candidates need their own approval and cannot inherit the pilot digest.
    for name in manifest:
        if name == pins.LOADER or name.startswith("components/"):
            continue
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(subprocess.check_output(
            ["git", "--no-replace-objects", "show", PILOT_MERGE + ":" + name], cwd=ROOT
        ))
    with pytest.raises(Finding, match="missing-or-linked-component"):
        pins.manifest(tmp_path)
    original = pins.manifest(tmp_path, approved_digest=pins.ORIGINAL_PILOT)
    assert pins.hash_manifest(original) == pins.ORIGINAL_PILOT
    assert len(original) == 56
    assert pins.hash_manifest(original) in record
    assert pins.hash_manifest(manifest) != pins.hash_manifest(original)
    pins.git_files(ROOT, git(ROOT, "rev-parse", "HEAD"), manifest)
    assert "provisional-review.md" in (ROOT / "README.md").read_text()
    # Feature 050 landed without changing any contract. Keep that proof
    # tied to the merge recorded in evidence/provisional-release.md.
    assert not git(ROOT, "diff", "--name-only", BASE, PILOT_MERGE, "--", "contracts")
    # Preserve the live comparison too. Only the exact new assembly pins
    # can be additions. The four edits come from the ratified change
    # separate-shared-contract-tools. Every other edit, rename or deletion
    # still fails.
    assert git(ROOT, "diff", "--name-status", "--no-renames",
               BASE, "HEAD", "--", "contracts").splitlines() == [
        "M\tcontracts/README.md",
        "M\tcontracts/hermes-runtime/README.md",
        "M\tcontracts/hermes-runtime/fixtures/index.yaml",
        "M\tcontracts/manifest.yaml",
        "A\tcontracts/openxmesh-pin.yaml",
        "A\tcontracts/openxmind-pin.yaml",
        "A\tcontracts/openxmuscle-pin.yaml",
    ]
    for marker in ("duplicate-execution", "replayed-evidence", "missing-required-check"):
        assert marker in record


def test_separate_older_release_and_reversal(tmp_path):
    # Model a separately pinned immutable release. All checker bytes are read
    # from the pre-implementation tree. Neither source is copied into the domain.
    release = tmp_path / "released"
    domain = tmp_path / "domain"
    release.mkdir()
    git(release, "init", "-q")
    for path in ["scripts/" + name for name in pack.CORE] + [
        *git(
            ROOT, "ls-tree", "-r", "--name-only", BASE, "--", "examples/client-identity-roster"
        ).splitlines(),
        "contracts/manifest.yaml",
        "contracts/schemas/xfactory-client-identity-roster.schema.yaml",
    ]:
        data = subprocess.check_output(["git", "show", BASE + ":" + path], cwd=ROOT)
        dest = release / path
        dest.parent.mkdir(exist_ok=True, parents=True)
        dest.write_bytes(data)
    git(release, "add", "--", "scripts", "contracts", "examples")
    git(
        release,
        "-c",
        "user.name=Fixture",
        "-c",
        "user.email=fixture@example.invalid",
        "-c",
        "commit.gpgsign=false",
        "commit",
        "-qm",
        "Synthetic release",
    )
    previous = git(release, "rev-parse", "HEAD")
    candidate = git(ROOT, "rev-parse", "HEAD")
    for folder in ("workflows", "schemas", "headless"):
        (domain / folder).mkdir(parents=True)
    stack = domain / "stack.yaml"
    original = "schemas: {}\nworkflows: {}\nxfactory:\n  contract_ref: " + previous + "\n"
    stack.write_text(original)
    (domain / "schemas/README.md").write_text("")
    assert (
        pack.execute(domain, release, previous, None, False, None, set(), None, tmp_path / "before")
        == 4
    )
    header = domain / "headless"
    declaration = json.loads((DATA / "examples/durable.json").read_bytes())
    frozen = hashlib.sha256((release / "contracts/manifest.yaml").read_bytes()).hexdigest()
    manifest = pins.hash_manifest(pins.manifest(ROOT))
    declaration["release"].update(commit=previous, manifest=frozen, tag="4.9.0")
    declaration["pilot"].update(commit=candidate, manifest=manifest)
    approval = dict(
        owner="fixture-review",
        mode="pilot",
        release=previous,
        release_manifest=frozen,
        release_tag="4.9.0",
        commit=candidate,
        manifest=manifest,
    )
    (header / "declaration.json").write_text(json.dumps(declaration))
    shutil.copy(DATA / "examples/durable-inventory.json", header / "inventory.json")
    shutil.copy(ROOT / pins.FIXTURE / "nested.json", header / "target.json")
    withdrawn = hashlib.sha256((release / "scripts" / pack.CORE[0]).read_bytes()).hexdigest()
    with pytest.raises(Finding, match="withdrawn"):
        pack.execute(
            domain,
            release,
            previous,
            declaration,
            True,
            approval,
            {withdrawn},
            ROOT,
            tmp_path / "blocked",
        )
    assert not (tmp_path / "blocked").exists()
    output = tmp_path / "proof"
    assert (
        pack.execute(domain, release, previous, declaration, True, approval, set(), ROOT, output)
        == 5
    )
    report = json.loads((output / "report.json").read_text())
    assert report["pilot_commit"] == candidate and report["release_commit"] == previous
    assert report["pilot"] == manifest and report["release"] == frozen
    assert report["environment"] == "offline" and report["evidence"] == "fixture-only"
    (header / "declaration.json").unlink()
    with pytest.raises(Finding, match="missing-declaration"):
        pack.execute(
            domain, release, previous, None, True, approval, set(), ROOT, tmp_path / "omitted"
        )
    assert (
        pack.execute(domain, release, previous, None, False, None, set(), None, tmp_path / "after")
        == 4
    )
    assert stack.read_text() == original
