"""Exercise the operator boundary without installing a candidate CLI."""
from pathlib import Path

import pytest

from scripts.migration_assurance import command, rehearsal


def args(repo, manifest, output):
    return ["compare", "--repo", str(repo), "--before", "HEAD", "--after", "HEAD",
            "--candidate-pin", str(manifest), "--output", str(output)]


def test_external_manifest_keeps_parent_aliases(tmp_path):
    real = tmp_path / "manifests"
    real.mkdir()
    manifest = real / "candidate.yaml"
    manifest.touch()
    alias = tmp_path / "mount"
    alias.symlink_to(real, target_is_directory=True)
    assert command.candidate_source(alias / manifest.name, tmp_path / "repo") == manifest


@pytest.mark.parametrize("choice", ["linked-option", "linked-selector", "target", "mismatch"])
def test_selection_refuses_before_snapshot_or_install(tmp_path, monkeypatch, choice):
    repo = tmp_path / "factory"
    repo.mkdir()
    external = tmp_path / "external.yaml"
    external.touch()
    link = tmp_path / "linked.yaml"
    link.symlink_to(external)
    target = repo / "candidate.yaml"
    target.touch()
    other = tmp_path / "other.yaml"
    other.touch()
    selected, option = {
        "linked-option": (external, link),
        "linked-selector": (link, external),
        "target": (target, target),
        "mismatch": (external, other),
    }[choice]
    monkeypatch.setenv(rehearsal.SELECTOR, str(selected))
    monkeypatch.setattr(command, "git", lambda *a: pytest.fail("unexpected Git access"))
    monkeypatch.setattr(rehearsal, "install", lambda *a: pytest.fail("unexpected install"))
    output = tmp_path / "evidence"
    assert command.main(args(repo, option, output)) == 2
    assert not output.exists()


@pytest.mark.parametrize("body", ["version: 2\nversion: 3\n", "version: [",
                                   "version: !!bool typo\n"])
def test_broken_candidate_is_an_incomplete_run(tmp_path, monkeypatch, capsys, body):
    repo = tmp_path / "target"
    repo.mkdir()
    manifest = tmp_path / "candidate.yaml"
    manifest.write_text(body)
    output = tmp_path / "reports"
    monkeypatch.setenv(rehearsal.SELECTOR, str(manifest))

    def fake_git(root, *parts):
        if parts[0] == "rev-parse":
            return str(repo).encode()
        return b"local\0https://github.com/example/factory.git\0"

    def snapshot(root, ref, dest):
        Path(dest).mkdir()
        return {"commit": "fixture", "files": {}}

    monkeypatch.setattr(command, "git", fake_git)
    monkeypatch.setattr(command, "snapshot", snapshot)
    monkeypatch.setattr(rehearsal, "install", lambda *a: pytest.fail("unexpected install"))
    assert command.main(args(repo, manifest, output)) == 2
    assert "Incomplete assurance run" in capsys.readouterr().err
    assert not (output / "report.json").exists()
