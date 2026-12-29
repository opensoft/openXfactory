from scripts.headless_profile.bindings import check_bindings, discover, translate
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "scripts/headless_profile/data"
EX = DATA / "examples"


def sample(name):
    return json.loads((EX / (name + ".json")).read_text())


@pytest.mark.parametrize("case_id", ["A01", "A02", "A03", "A04"])
def test_scenario(case_id):
    p, inventory = sample("durable"), sample("durable-inventory")
    check_bindings(p, inventory)
    if case_id == "A01":
        expected = dict(versions=["1.0.0"], available=True, actions={"command": 7})
        assert discover(p, {"command": 7, "undeclared": 5}, {"command"}) == expected
        assert discover(p, {"command": 7}, set())["actions"] == {}
        assert discover(sample("read-only"), {"command": 7}, {"command"})["actions"] == {}
    elif case_id == "A02":
        assert discover(p, None, {"list"}) == dict(versions=["1.0.0"], available=False, actions={})
        assert discover(p, {}, {"list"}) == dict(versions=["1.0.0"], available=True, actions={})
    elif case_id == "A03":
        for caller in inventory["callers"]:
            for request in caller["requests"]:
                old = request["path"]
                request["path"] = "/absent"
                with pytest.raises(ValueError, match="/absent"):
                    check_bindings(p, inventory)
                request["path"] = old
        p["openapi"][0]["input"] = "intent"
        with pytest.raises(ValueError, match="openapi"):
            check_bindings(p, inventory)
    else:
        for code in ["local-conflict", "alternate"]:
            p["outcomes"][2]["code"] = code
            for b in p["bindings"]:
                b["codes"][2] = code
            check_bindings(p, inventory)
            assert translate(p, code) == "conflict"
        with pytest.raises(ValueError):
            translate(p, "other")


@pytest.mark.parametrize(
    "field,bad",
    [
        ("version", "2.0.0"),
        ("codes", ["ok"]),
        ("retry", dict(attempts=3, delay=6, budget=5)),
        ("role", "command"),
        ("independent", False),
    ],
)
def test_inconsistent_mapping(field, bad):
    p = sample("durable")
    p["bindings"][1][field] = bad
    with pytest.raises(ValueError):
        check_bindings(p, sample("durable-inventory"))
