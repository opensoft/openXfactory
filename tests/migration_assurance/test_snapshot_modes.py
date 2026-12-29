"""Exercise committed README evidence and executable modes in disposable trees."""

from datetime import date
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from scripts.migration_assurance import inventory, rehearsal


NAME = "add-access"
PACKET = Path("openspec/changes") / NAME
HELPER = PACKET / "review/verify.py"
CANON = Path("openspec/specs/access/spec.md")
CONFIG = Path("openspec/config.yaml")
INDEX = ("## OpenSpec Records\n\n- [Access](openspec/changes/add-access/proposal.md)\n"
         "  · [Ratified 2026-11-20](review/ratification.md)\n")


@pytest.fixture
def snapshot(tmp_path, monkeypatch):
    """Supply Git's two object streams without depending on checkout modes."""
    def materialize(ref, index):
        rows = {
            HELPER: ("100755", b"pass\n"),
            CANON: ("100644", b"### Requirement: Access\nAccess SHALL be checked.\n"),
            CONFIG: ("100644", b"schema: spec-driven\n"),
            Path("README.md"): ("100644", index.encode()),
        }
        listing, blobs = b"", b""
        for path, (mode, data) in rows.items():
            oid = inventory.digest(data)
            listing += f"{mode} blob {oid}\t{path}\0".encode()
            blobs += f"{oid} blob {len(data)}\n".encode() + data + b"\n"

        def git(repo, command, *args, **kwargs):
            return {"rev-parse": ref.encode(), "ls-tree": listing, "cat-file": blobs}[command]

        monkeypatch.setattr(inventory, "git", git)
        dest = tmp_path / ref
        return inventory.snapshot(tmp_path, ref, dest), dest

    return materialize


def test_readme_bytes_participate_without_entering_cli_trees(snapshot):
    before, left = snapshot("before", INDEX)
    after, right = snapshot("after", INDEX.replace("2026-11-20", "2026-01-01"))
    assert before["files"]["README.md"]["sha256"] == inventory.digest(INDEX.encode())
    assert not (left / "README.md").exists()
    report = inventory.compare(before, after, left, right)
    assert report["blocks"] == [["README.md", "Ratification or approval evidence changed"]]
    diff = "".join(report["diff"])
    assert "2026-11-20" in diff and "2026-01-01" in diff


def test_validation_copies_preserve_and_detect_mode_changes(snapshot, tmp_path, monkeypatch):
    _, tree = snapshot("source", INDEX)
    initial = rehearsal._hashes(tree)

    def validate(out, raw, *args):
        assert (raw / HELPER).stat().st_mode & 0o111 == 0o111
        (raw / HELPER).chmod(0o644)
        return {"exit": 0}

    def invoke(out, argv, shared, env):
        assert (shared / HELPER).stat().st_mode & 0o111 == 0o111
        assert not (shared / CANON).stat().st_mode & 0o111
        (shared / CANON).chmod(0o755)
        return SimpleNamespace(returncode=0, stdout=rehearsal.completion(shared, 0).encode())

    monkeypatch.setattr(rehearsal, "validate", validate)
    monkeypatch.setattr(rehearsal, "invoke", invoke)
    receipt = rehearsal._validation_runs(tmp_path, tree, initial, None, "factory", None, {})
    assert receipt["raw_drift"] and receipt["shared_drift"]
    assert rehearsal._hashes(tree) == initial


@pytest.mark.parametrize("stage, field", [
    ("clean", None), ("packet", "packet_drift"), ("unrelated", "unrelated_drift"),
    ("canonical", "canonical_mode_drift"), ("post", "validation_drift"),
])
def test_archive_chmod_without_byte_changes(snapshot, tmp_path, monkeypatch, stage, field):
    _, tree = snapshot("source", INDEX)
    folder = date.today().isoformat() + "-" + NAME

    def invoke(out, argv, root, env):
        moved = root / "openspec/changes/archive" / folder
        moved.parent.mkdir()
        (root / PACKET).rename(moved)
        script = moved / HELPER.relative_to(PACKET)
        assert script.stat().st_mode & 0o111 == 0o111
        if stage == "packet":
            script.chmod(0o644)
        if stage == "unrelated":
            (root / CONFIG).chmod(0o755)
        if stage == "canonical":
            (root / CANON).chmod(0o755)
        result = {"archive": {"change": NAME, "archivedAs": folder}}
        return SimpleNamespace(returncode=0, stdout=json.dumps(result))

    def validate(out, root, *args):
        if stage == "post":
            (root / CANON).chmod(0o755)
        return {"exit": 0}

    monkeypatch.setattr(rehearsal, "validate", validate)
    monkeypatch.setattr(rehearsal, "invoke", invoke)
    receipt, _ = rehearsal.archive(tmp_path, tree, NAME, None, {})
    assert receipt["canonical"] == {"access/spec.md": inventory.digest((tree / CANON).read_bytes())}
    report = {"blocks": [], "review": []}
    rehearsal._archive_findings(report, NAME, "candidate", receipt)
    assert len(report["blocks"]) == int(bool(field))
    if field:
        assert receipt[field]
