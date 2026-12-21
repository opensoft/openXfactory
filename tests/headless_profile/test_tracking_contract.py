import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "scripts/headless_profile/data"


def test_frozen_tracking_coverage():
    table = json.loads((DATA / "tracking.json").read_text())
    suite = json.loads((DATA / "tracking-vectors.json").read_text())
    assert table["table"] == suite["table"] == "tracking"
    assert table["edition"] == suite["edition"] == 1
    assert set(suite["base"]) == table["state"].keys() | table["policy"].keys()
    cases = suite["cases"]
    assert len(cases) == len({v["id"] for v in cases}) == 35
    assert all(v["effects"] == 0 for v in cases)
    assert sum(v["expected"] is None for v in cases) == 5
    leaves = {edge for node in table["nodes"].values() for edge in node[3:] if ":" in edge}
    expected = {v["id"]: v["expected"] for v in cases}
    assert set(expected.values()) == leaves | {None}
    assert expected["alias-reload"] == "retry:original-key"
    assert expected["at-retention"] == "refuse:expired"
    assert expected["purpose"] == "refuse:conflict"
    assert expected["exhausted"] == "stop:budget"
