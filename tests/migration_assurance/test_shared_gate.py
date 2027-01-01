"""The shared verifier must complete and must see the policy we compared."""
import os
import re
import shutil
from pathlib import Path

import pytest

from scripts.migration_assurance import rehearsal as rh


@pytest.fixture
def candidate(tmp_path):
    body = rh.PIN.read_text()
    pin = rh.strict_load(body)
    lock = pin["lockfile"]
    shutil.copyfile(rh.PIN.parent / lock, tmp_path / lock)
    path = tmp_path / "candidate.yaml"
    body, count = re.subn(r"(?m)^version:.*$", 'version: "99.0.0"', body)
    assert count == 1
    path.write_text(body)
    return path, tmp_path / lock


def test_shared_citation_cannot_be_changed_as_yaml_comment(candidate):
    path, _ = candidate
    assert rh.pair(path)["candidate"]["version"] == "99.0.0"
    text = path.read_text()
    edited, count = re.subn(r"(?m)(, #)\d+$", r"\g<1>99999", text, count=1)
    assert count and rh.strict_load(edited) == rh.strict_load(text)
    path.write_text(edited)
    with pytest.raises(ValueError, match="unchanged governance"):
        rh.pair(path)


@pytest.mark.parametrize("index", [0, 1], ids=["manifest", "lock"])
@pytest.mark.parametrize("problem", ["writable", "multi-link", "oversized", "symlink"])
def test_read_controls_apply_before_install(candidate, index, problem, monkeypatch, tmp_path):
    path = candidate[index]
    other = tmp_path / "other"
    if problem == "writable":
        path.chmod(0o664)
    elif problem == "multi-link":
        os.link(path, other)
    elif problem == "oversized":
        with path.open("ab") as stream:
            stream.truncate(16 * 1024 * 1024 + 1)
    else:
        path.rename(other)
        path.symlink_to(other)
    monkeypatch.setattr(rh, "install", lambda *a: pytest.fail("unexpected installation"))
    with pytest.raises(ValueError, match="Invalid candidate"):
        rh.rehearse(tmp_path, tmp_path, None, None, candidate[0], "fixture", {})


def run_shared(tmp_path, monkeypatch, body):
    scripts = tmp_path / "scripts"
    adapter = Path("scripts/migration_assurance/shared_gate.py")
    (tmp_path / adapter.parent).mkdir(parents=True)
    shutil.copyfile(rh.ROOT / adapter, tmp_path / adapter)
    (scripts / "validate-openspec-cli-pin.py").write_text("def main(args):\n    " + body + "\n")
    tree = tmp_path / "tree"
    (tree / "openspec").mkdir(parents=True)
    monkeypatch.setattr(rh, "ROOT", tmp_path)
    monkeypatch.setattr(rh, "validate", lambda *a: {"exit": 1, "coverage_errors": []})
    return rh._validation_runs(tmp_path / "out", tree, rh._hashes(tree),
                               tmp_path / "pin", "fixture", None, dict(os.environ))


@pytest.mark.parametrize("body", [
    "raise RuntimeError('interrupted validation')",
    "raise SystemExit(1)",
    "raise SystemExit(0)",
    "print('{\"repo\": \"/different-run\", \"shared_gate\": 1}')\n    raise SystemExit(1)",
])
def test_gate_without_a_matching_completion_is_incomplete(tmp_path, monkeypatch, body):
    with pytest.raises(ValueError, match="Incomplete shared gate"):
        run_shared(tmp_path, monkeypatch, body)


def test_shared_gate_uses_selected_identity_over_inherited_git(tmp_path, monkeypatch):
    from types import SimpleNamespace
    from unittest.mock import patch

    repo = tmp_path / "target"
    (repo / "openspec").mkdir(parents=True)
    inherited = "'remote.origin.url=https://example.invalid/other.git'"
    monkeypatch.setenv("GIT_CONFIG_PARAMETERS", inherited)
    monkeypatch.setenv("GIT_DIR", str(tmp_path / "foreign"))
    monkeypatch.setattr(rh, "validate", lambda *args: {})

    def invoke(_out, _argv, shared, env):
        assert "GIT_DIR" not in env
        with patch.dict(os.environ, env, clear=True):
            assert rh.verifier.repository_identity(shared) == "selected"
        return SimpleNamespace(returncode=0, stdout=rh.completion(shared, 0).encode())

    monkeypatch.setattr(rh, "invoke", invoke)
    rh._validation_runs(tmp_path, repo, rh._hashes(repo), tmp_path / "pin",
                        "example/selected.git", None, rh.git_environment())
    assert os.environ["GIT_CONFIG_PARAMETERS"] == inherited


def test_completed_gate_preserves_original_candidate_exception(tmp_path, monkeypatch):
    receipt = run_shared(tmp_path, monkeypatch, "return 1")
    assert receipt["shared_gate"] == 1 and receipt["shared_completed"]
    report = {"blocks": [], "review": []}
    rh._validation_findings(report, "original", "candidate", receipt)
    assert not report["blocks"] and not report["review"]
    receipt.pop("shared_completed")
    rh._validation_findings(report, "original", "candidate", receipt)
    assert report["blocks"]


def test_original_manifest_rotation_cannot_change_installer_or_gate(candidate, tmp_path,
                                                                    monkeypatch):
    """Read the actual selected bytes at every boundary during a temporary replacement."""
    from types import SimpleNamespace

    source, lock = candidate
    original = source.read_bytes(), lock.read_bytes()
    old = rh.pair(source)
    tree = tmp_path / "tree"
    (tree / "openspec/specs/one").mkdir(parents=True)
    (tree / "openspec/specs/one/spec.md").write_text("initial")
    monkeypatch.setenv("GIT_DIR", str(tmp_path / "foreign"))
    reads = []

    def invoke(out, argv, cwd, env):
        assert "GIT_DIR" not in env
        if "--pin" in argv:
            selected = Path(argv[argv.index("--pin") + 1])
            assert str(selected) == env[rh.SELECTOR]
            assert selected not in (source, rh.PIN)
            name = selected.parent.name
            reads.append((name, out.name))
            if name == "candidate":
                edited, count = re.subn(rb"(?m)(, #)\d+$", rb"\g<1>99999", original[0], count=1)
                assert count == 1
                try:
                    source.write_bytes(edited)
                    lock.write_bytes(b"rotated")
                    assert selected.read_bytes() == original[0]
                    assert (selected.parent / lock.name).read_bytes() == original[1]
                finally:
                    source.write_bytes(original[0])
                    lock.write_bytes(original[1])
            if out.name == "shared":
                return SimpleNamespace(returncode=0, stdout=rh.completion(cwd, 0).encode())
            Path(env["GITHUB_PATH"]).write_text(str(tmp_path / name))
        if "--version" in argv:
            return SimpleNamespace(returncode=0, stdout=old[out.name]["version"].encode())
        return SimpleNamespace(returncode=0)

    monkeypatch.setattr(rh, "invoke", invoke)
    monkeypatch.setattr(rh, "validate", lambda *_: {"exit": 0, "coverage_errors": []})
    report = {"blocks": [], "review": []}
    rh.rehearse(tmp_path, tmp_path, tree, tree, source, "fixture", report)
    assert report["pins"] == old
    assert not report["blocks"]
    assert reads == [(name, stage) for name in ("baseline", "candidate")
                     for stage in (name, "shared", "shared")]
