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


def test_completed_gate_preserves_original_candidate_exception(tmp_path, monkeypatch):
    receipt = run_shared(tmp_path, monkeypatch, "return 1")
    assert receipt["shared_gate"] == 1 and receipt["shared_completed"]
    report = {"blocks": [], "review": []}
    rh._validation_findings(report, "original", "candidate", receipt)
    assert not report["blocks"] and not report["review"]
    receipt.pop("shared_completed")
    rh._validation_findings(report, "original", "candidate", receipt)
    assert report["blocks"]
