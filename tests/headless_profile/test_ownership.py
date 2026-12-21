import re
import subprocess

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FEATURE = ROOT / "specs/050-headless-factory-profile"
CHANGE = "standardize-headless-api-first-factories"
PACKET = "openspec/changes/" + CHANGE
DATA = ROOT / "scripts/headless_profile/data"


def test_register():
    path = "docs/domain-neutralization-candidate-register.md"
    original = subprocess.check_output(["git", "show", "990ef6ef921613ff839fae81eda6350d1a6ee6aa:" + path],
                                       cwd=ROOT, text=True)
    report = (FEATURE / "evidence/ownership.md").read_text()
    baseline = (FEATURE / "evidence/baseline.md").read_text()
    pattern = r"^\| (\w+Xfactory) `([0-9a-f]{40})`.*"
    rows = re.findall(pattern, original.split("### DTN-027:")[1], re.M)
    assert [name for name, _ in rows] == ["codeXfactory", "opsXfactory", "medXfactory"]
    assert rows == re.findall(pattern, (ROOT / path).read_text().split("### DTN-027:")[1], re.M)
    for name, rev in rows:
        assert name + " `" + rev + "`" in report and rev in baseline
    assert len(set(re.findall(r"`([0-9a-f]{64})`", report))) == 6
    for token in ("openXfactory", "managing factory", "R1–R10", "blocked", "synthetic"):
        assert token in report
    assert "evidence/ownership.md" in (ROOT / "README.md").read_text()
