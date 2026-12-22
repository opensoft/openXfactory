import json
from pathlib import Path


def test_matrix_is_total():
    data = Path(__file__).resolve().parents[2] / "scripts/headless_profile/data"
    matrix = json.loads((data / "authority.json").read_text())
    assert matrix["kind"] == "authorization-vectors" and matrix["schema_version"] == 1
    assert set(matrix["paths"]) == {"http", "rpc", "adapter", "schedule"}
    for cases in matrix["paths"].values():
        assert [(v["case"], v["expected"]) for v in cases] == [
            ("permit", "permit"),
            ("deny", "deny"),
            ("missing-approval", "missing-approval"),
            ("revoked", "revoked"),
            ("stale", "stale"),
            ("job", "deny"),
            ("purpose", "deny"),
            ("intent", "missing-approval"),
        ]
        assert len({json.dumps(v["changes"], sort_keys=True) for v in cases}) == 8
