import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SPEC = ROOT / "specs/051-omnigate-ring-contracts"
SOURCE = ROOT / "openspec/changes/add-omnigate-rings/specs"
DATA = ROOT / "scripts/omnigate_rings/data"


def check(rows):
    facts = {}
    for prefix, folder in zip(
        "PIRC",
        [
            "omnigate-participation",
            "workstation-intake",
            "omnigate-rings",
            "omnigate-compute-sharing",
        ],
    ):
        n = 0
        doc = (SOURCE / folder / "spec.md").read_text()
        for block in doc.split("### Requirement: ")[1:]:
            for title in re.findall("^#### Scenario: (.*)", block, re.MULTILINE):
                n += 1
                facts[f"{prefix}{n:02}"] = (block.splitlines()[0], title)
    assert len(facts) == 36 and len({r for r, t in facts.values()}) == 12
    assert len(rows) == 40 and {r["id"] for r in rows} == set(facts) | {
        "X01",
        "X02",
        "X03",
        "X04",
    }
    tr = (SPEC / "traceability.md").read_text()
    for r in rows:
        if r["id"] in facts:
            assert facts[r["id"]] == (r["requirement"], r["title"])
        assert r["id"] + " · " + r["title"] in tr
        assert (
            r["owner"]
            and r["evidence"]
            and r["owner"] in tr
            and r["story"] in range(1, 6)
        )
        assert any(
            r["owner"] in line and r["requirement"] in line and r["evidence"] in line
            for line in tr.splitlines()
        )


def test_contract_coverage():
    rows = json.loads((DATA / "coverage.json").read_text())["families"]
    check(rows)
    for broken in (
        rows[:-1],
        rows + [rows[1]],
        [dict(rows[0], owner="")] + rows[1:],
        [dict(rows[0], title="unexpected")] + rows[1:],
    ):
        with pytest.raises(AssertionError):
            check(broken)
