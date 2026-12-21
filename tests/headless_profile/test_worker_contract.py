import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "scripts/headless_profile/data"


def test_frozen_worker_coverage():
    table = json.loads((DATA / "worker.json").read_text())
    suite = json.loads((DATA / "worker-vectors.json").read_text())
    assert table["table"] == suite["table"] == "worker"
    assert table["edition"] == suite["edition"] == 1
    assert set(suite["base"]) == table["state"].keys() | table["policy"].keys()
    cases = suite["cases"]
    assert len(cases) == len({v["id"] for v in cases}) == 43
    assert all(v["effects"] == 0 for v in cases)
    assert sum(v["expected"] is None for v in cases) == 5
    leaves = {edge for node in table["nodes"].values() for edge in node[3:] if ":" in edge}
    expected = {v["id"]: v["expected"] for v in cases}
    assert set(expected.values()) == leaves | {None}
    assert expected["before-fence"] == "reconcile:original-reference"
    assert expected["after-fence"] == "send:fenced"
    assert expected["human"] == "resolve:disposition"
    assert expected["expired"] == expected["inflight"] == "suspend:uncertain"
