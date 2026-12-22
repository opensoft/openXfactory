import hashlib
import json
import re
import subprocess

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FEATURE = ROOT / "specs/050-headless-factory-profile"
CHANGE = "standardize-headless-api-first-factories"
PACKET = "openspec/changes/" + CHANGE
DATA = ROOT / "scripts/headless_profile/data"


def test_exact_case_index():
    report = json.loads(
        subprocess.check_output(["openspec", "show", CHANGE, "--json", "--deltas-only"], cwd=ROOT)
    )
    assert len(report["deltas"]) == 15
    assert sum(d["operation"] == "ADDED" for d in report["deltas"]) == 14
    matrix = (FEATURE / "traceability.md").read_text()
    tasks = (FEATURE / "tasks.md").read_text()
    cases = []
    groups = dict(
        A="factory-api-first",
        H="factory-headless-execution",
        C="factory-client-independence",
        R="factory-runtime-components",
        K="domain-conformance-checks",
    )
    fr = 0
    for prefix, capability in groups.items():
        raw = (ROOT / PACKET / "specs" / capability / "spec.md").read_text()
        blocks = raw.split("### Requirement: ")[1:]
        deltas = [d for d in report["deltas"] if d["spec"] == capability]
        assert raw.count("#### Scenario: ") == sum(
            len(d["requirement"]["scenarios"]) for d in deltas
        )
        number = 0
        for block, delta in zip(blocks, deltas, strict=True):
            fr += 1
            items = block.split("#### Scenario: ")[1:]
            assert items
            for item, parsed in zip(items, delta["requirement"]["scenarios"], strict=True):
                number += 1
                key = f"{prefix}{number:02d}"
                title, body = item.split("\n", 1)
                body = body.split("\n## ")[0].strip()
                assert parsed["rawText"].strip() == body
                (row,) = [s for s in matrix.splitlines() if s.startswith(f"| {key} |")]
                assert title in row and f"FR-{fr:03d}" in row
                primary = re.search(r"T\d{3}", row)[0]
                (task,) = [
                    s for s in tasks.splitlines() if s.startswith("- [") and s[6:10] == primary
                ]
                module = re.search(r"tests/headless_profile/test_\w+\.py", task)[0]
                cases.append(
                    dict(
                        id=key,
                        title=title,
                        requirement=f"FR-{fr:03d}",
                        body_sha256=hashlib.sha256(body.encode()).hexdigest(),
                        node=f"{module}::test_scenario[{key}]",
                    )
                )
    assert fr == 15 and len(cases) == len({c["title"] for c in cases}) == 78
    assert cases[-6]["title"] == "A synthetic result cannot replace required operating evidence"
    inherited = (ROOT / "openspec/specs/domain-conformance-checks/spec.md").read_text()
    for case in cases[-5:-1]:
        assert "#### Scenario: " + case["title"] in inherited
    assert json.loads((DATA / "cases.json").read_text()) == dict(
        schema_version=1, kind="case-index", cases=cases
    )
