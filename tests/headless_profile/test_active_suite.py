import json
import shutil
from pathlib import Path
import subprocess
import sys

import pytest
from scripts.headless_profile import suite
from scripts.headless_profile.document import Finding

ROOT = Path(__file__).resolve().parents[2]
FIX = ROOT / "tests/headless_profile/fixtures/isolated"
DECL = ROOT / "scripts/headless_profile/data/examples/durable.json"


def invoke(tmp_path, model="flat", defect="none"):
    config = json.loads((FIX / (model + ".json")).read_bytes())
    path = tmp_path / "fixture.json"
    path.write_text(json.dumps(config | dict(defect=defect)))
    return subprocess.run(
        [
            sys.executable,
            ROOT / "scripts/check-headless-architecture.py",
            "--domain",
            FIX,
            "--target",
            path,
            "--declaration",
            DECL,
            "--seed",
            "573",
            "--output",
            tmp_path / "results",
        ],
        timeout=240,
        capture_output=True,
        text=True,
    )


@pytest.mark.parametrize("model", ["flat", "nested"])
def test_positive(tmp_path, model):
    p = invoke(tmp_path, model)
    assert p.returncode == 0, (p.stdout, p.stderr)
    result = json.loads(p.stdout)
    assert result["cases"] == 53 and result["scope"] == "fixture-only"
    root = tmp_path / "results"
    data = json.loads((root / "report.json").read_bytes())
    assert result["run"] == data["run"] and data["model"] == model
    # Seed 573 replays the same fault order across models, independently of registration order.
    assert [row["case"] for row in data["receipts"][:4]] == ["H24", "C03", "C04", "H16"]
    assert len({row["challenge"] for row in data["receipts"]}) == 53
    assert data["controls"]["negative"]["effects"] == 2
    assert all(key not in json.dumps(data) for key in ('"token"', '"credential"', '"payload"'))
    cmd = [
        sys.executable,
        ROOT / "scripts/validate-headless-evidence.py",
        "--scope",
        root / "scope.json",
        "--report",
        root / "report.json",
        "--json",
    ]
    assert subprocess.run(cmd, capture_output=True).returncode == 0
    assert subprocess.run(cmd, capture_output=True).returncode == 1
    copied = tmp_path / "moved"
    shutil.copytree(root, copied)
    repeated = subprocess.run(
        [str(v).replace(str(root), str(copied)) for v in cmd], capture_output=True
    )
    assert repeated.returncode == 1 and json.loads(repeated.stdout)["reason"] == "replayed-evidence"


@pytest.mark.parametrize(
    "defect,error",
    [
        ("duplicate", "duplicate-execution"),
        ("case-duplicate", "duplicate-execution"),
        ("replay", "replayed-evidence"),
        ("skip", "missing-required-check"),
    ],
)
def test_reject(tmp_path, defect, error):
    p = invoke(tmp_path, defect=defect)
    assert p.returncode == 1 and json.loads(p.stdout)["reason"] == error
    assert not (tmp_path / "results/report.json").exists()


def test_seeded_fault_only(monkeypatch):
    def substituted(cases):
        mapping = {k: e for k, (_, e) in cases.items()}
        return {"python": mapping, "node": mapping | {"seed-1-inflight": dict(decision="send")}}

    monkeypatch.setattr(suite.eq, "exercise", substituted)
    with pytest.raises(Finding, match="seed-1-inflight"):
        suite.compare_languages(351)
